---
name: tool-skill-routing
description: "Selects the narrowest relevant skill, tool, and execution mode for a task while keeping large domain instructions off the default path. Use when routing work, invoking tools, or deciding which specialist procedure to load."
metadata:
  version: "1.0.0"
---

# Tool and Skill Routing

## When to use / when not to use
**Use when:** A task spans multiple domains, has specialized tool requirements, or could trigger several overlapping skills.
**Do not use when:** The task is a simple answer needing no tools or specialist procedure.

## Inputs
- User intent and requested artifact/action.
- Available tools, permissions, and current repository context.
- Skill trigger descriptions and dependencies.

## Procedure
1. Classify the task by action and artifact, not project name.
2. Load one primary skill and only the minimal supporting skills; prefer core gates plus one domain workflow.
3. Choose tools by source authority and supported capability; do not invent unavailable actions.
4. Avoid loading all AI/ML or optional domain packs for general work; explain routing only when it affects a decision.

## Evidence required
Selected skill names, tool schemas, permission result, and source/command outputs.

## Pitfalls
Loading a broad skill on weak keyword overlap; duplicate routes; using a connector with insufficient scope.

## Verification
The selected workflow directly covers the task and the chosen tool's schema supports the intended action.

## Output format
Task class / Primary skill / Supporting skill / Tool / Permission / Why this route.
