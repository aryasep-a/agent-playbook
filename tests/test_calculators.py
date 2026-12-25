from __future__ import annotations
import argparse
import importlib.util
from pathlib import Path
import sqlite3
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from estimate_llm import estimate, build_parser
from token_flops_budget import calculate
from dataset_integrity import validate_records
from pii_scan import scan_text
from sqlite_dedup import initialize, insert_batch
from ngram_contamination import find_overlaps


def namespace(**kwargs):
    defaults = vars(build_parser().parse_args([
        "--vocab", "100", "--hidden", "16", "--layers", "2", "--intermediate", "32", "--heads", "4"
    ]))
    defaults.update(kwargs)
    if defaults.get("kv_heads") is None:
        defaults["kv_heads"] = defaults["heads"]
    return argparse.Namespace(**defaults)


def test_parameter_formula_known_case():
    result = estimate(namespace())
    # Embedding 1,600 + 2 layers * (attention 1,024 + MLP 1,536 + norms 32) + final norm 16 + output head 1,600
    assert result["parameters"] == 1_600 + 2 * (1_024 + 1_536 + 32) + 16 + 1_600


def test_gqa_kv_cache_and_fp32_logits_known_case():
    ns = namespace(vocab=100, hidden=16, layers=2, intermediate=32, heads=4, kv_heads=2,
                   batch=1, seq=8, dtype="fp16", fp32_logits=True, inference=True)
    result = estimate(ns)
    expected_kv_bytes = 2 * 2 * 1 * 8 * 2 * 4 * 2
    expected_logits_bytes = 1 * 8 * 100 * 4
    assert abs(result["memory_bytes_per_rank"]["kv_cache_inference"] - expected_kv_bytes) < 1e-12
    assert abs(result["memory_bytes_per_rank"]["logits"] - expected_logits_bytes) < 1e-12
    assert result["memory_bytes_per_rank"]["training_total_estimate"] == 0
    assert result["memory_bytes_per_rank"]["inference_total_estimate"] > 0


def test_parameter_calculator_rejects_non_divisible_heads():
    try:
        estimate(namespace(hidden=15))
    except ValueError as exc:
        assert "divisible" in str(exc)
    else:
        raise AssertionError("invalid dimensions were accepted")


def test_token_budget_and_flops_known_answer():
    args = argparse.Namespace(parameters=100_000_000, steps=100, microbatch=2,
                              sequence=512, accumulation=4, world_size=8,
                              target_tokens=1_000_000, measured_flops_per_second=0.0)
    result = calculate(args)
    assert result["tokens_per_optimizer_step"] == 32_768
    assert result["tokens_seen"] == 3_276_800
    assert result["training_flops_6nd"] == 1_966_080_000_000_000
    assert result["steps_for_target_tokens"] == 31


def test_token_budget_rejects_zero_world_size():
    args = argparse.Namespace(parameters=10, steps=1, microbatch=1, sequence=1,
                              accumulation=1, world_size=0, target_tokens=0,
                              measured_flops_per_second=0.0)
    try:
        calculate(args)
    except ValueError:
        pass
    else:
        raise AssertionError("zero world size was accepted")


def test_eos_integrity_accepts_valid_packed_records():
    result = validate_records([{"input_ids": [11, 12, 2, 17, 2], "document_token_lengths": [2, 1]}], eos_id=2)
    assert result["valid"] is True
    assert result["tokens"] == 5
    assert result["eos_tokens"] == 2


def test_eos_integrity_rejects_missing_and_adjacent_separators():
    result = validate_records([{"input_ids": [11, 12, 2, 2, 17], "document_token_lengths": [2, 1]}], eos_id=2)
    assert result["valid"] is False
    assert any("adjacent EOS" in error for error in result["errors"])
    assert any("unexpected EOS inside source document" in error for error in result["errors"])


def test_pii_scanner_positive_email_and_phone():
    findings = scan_text("Contact user@example.org or +62 812-3456-7890")
    assert {item["type"] for item in findings} == {"email", "phone"}
    assert len(findings) == 2


def test_pii_scanner_benign_false_positive_fixtures():
    benign = "Build v1.2.3 released 2026-12-25; host 192.168.1.10; model GPT-2 has 117M params."
    assert scan_text(benign) == []


def test_sqlite_batch_is_idempotent_and_transactional():
    connection = sqlite3.connect(":memory:")
    initialize(connection)
    assert insert_batch(connection, ["alpha", "beta", "alpha"]) == (2, 1)
    assert insert_batch(connection, ["alpha", "beta"]) == (0, 2)
    before = connection.execute("SELECT COUNT(*) FROM documents").fetchone()[0]
    try:
        insert_batch(connection, ["gamma", "delta"], fail_after=2)
    except RuntimeError:
        pass
    else:
        raise AssertionError("fault injection did not raise")
    after = connection.execute("SELECT COUNT(*) FROM documents").fetchone()[0]
    assert before == after == 2


def test_sqlite_batch_rolls_back_after_first_insert():
    connection = sqlite3.connect(":memory:")
    initialize(connection)
    try:
        insert_batch(connection, ["new-item", "second"], fail_after=1)
    except RuntimeError:
        pass
    assert connection.execute("SELECT COUNT(*) FROM documents").fetchone()[0] == 0


def test_ngram_contamination_detects_known_overlap():
    train = [{"id": "train-1", "text": "the quick brown fox jumps over the lazy dog"}]
    evaluation = [{"id": "eval-1", "text": "A QUICK brown fox jumps over the lazy dog today"}]
    result = find_overlaps(train, evaluation, size=5)
    assert result["contaminated_candidates"] == 1
    assert result["matches"][0]["eval_id"] == "eval-1"
    assert "train-1" in result["matches"][0]["train_ids"]


def test_ngram_contamination_ignores_short_common_phrase():
    train = [{"id": "train-1", "text": "the quick brown fox"}]
    evaluation = [{"id": "eval-1", "text": "the quick brown cat"}]
    result = find_overlaps(train, evaluation, size=4)
    assert result["contaminated_candidates"] == 0


def test_ngram_contamination_rejects_zero_size():
    try:
        find_overlaps([], [], size=0)
    except ValueError as exc:
        assert "positive" in str(exc)
    else:
        raise AssertionError("zero n-gram size was accepted")


def test_eos_integrity_rejects_missing_document_separator():
    result = validate_records([{"input_ids": [11, 12, 17, 18, 2], "document_token_lengths": [2, 1]}], eos_id=2)
    assert result["valid"] is False
    assert any("missing EOS separator" in error for error in result["errors"])


def test_eos_integrity_requires_document_lengths():
    result = validate_records([{"input_ids": [11, 2]}], eos_id=2)
    assert result["valid"] is False
    assert any("document_token_lengths" in error for error in result["errors"])


def test_chunked_cross_entropy_logits_memory_known_case():
    ns = namespace(vocab=100, hidden=16, layers=1, intermediate=32, heads=4,
                   batch=2, seq=4, ce_chunk_rows=3, dtype="bf16")
    result = estimate(ns)["memory_bytes_per_rank"]
    assert result["full_logits_reference"] == 2 * 4 * 100 * 2
    assert result["chunked_logits_peak"] == 3 * 100 * 2
    assert result["logits"] == 600
    assert result["effective_ce_chunk_rows"] == 3
    assert result["logits"] < result["full_logits_reference"]


def test_chunked_cross_entropy_fp32_logits_and_oversized_chunk():
    ns = namespace(vocab=50, hidden=16, layers=1, intermediate=32, heads=4,
                   batch=1, seq=4, ce_chunk_rows=99, fp32_logits=True)
    result = estimate(ns)["memory_bytes_per_rank"]
    assert result["full_logits_reference"] == 4 * 50 * 4
    assert result["chunked_logits_peak"] == result["full_logits_reference"]
    assert result["effective_ce_chunk_rows"] == 4


def test_chunked_cross_entropy_rejects_negative_chunk_rows():
    try:
        estimate(namespace(ce_chunk_rows=-1))
    except ValueError as exc:
        assert "cannot be negative" in str(exc)
    else:
        raise AssertionError("negative CE chunk rows were accepted")


def test_chunked_ce_does_not_change_inference_logits_memory():
    ns = namespace(vocab=50, hidden=16, layers=1, intermediate=32, heads=4,
                   batch=1, seq=4, ce_chunk_rows=1, inference=True)
    result = estimate(ns)["memory_bytes_per_rank"]
    assert result["logits"] == result["full_logits_reference"] == 4 * 50 * 2
    assert result["effective_ce_chunk_rows"] == 4


def test_parameter_calculator_rejects_non_finite_activation_factor():
    try:
        estimate(namespace(activation_factor=float("nan")))
    except ValueError as exc:
        assert "finite" in str(exc)
    else:
        raise AssertionError("NaN activation factor was accepted")


def test_token_budget_rejects_non_finite_measured_throughput():
    args = argparse.Namespace(parameters=10, steps=1, microbatch=1, sequence=1,
                              accumulation=1, world_size=1, target_tokens=0,
                              measured_flops_per_second=float("nan"))
    try:
        calculate(args)
    except ValueError as exc:
        assert "finite" in str(exc)
    else:
        raise AssertionError("NaN measured throughput was accepted")
