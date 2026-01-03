**Content for `AGENTS.md`:**
```markdown
# AGENTS.md

## Purpose

This project uses **Spec-Driven Development (SDD)** where no code is written until specifications are complete and approved.

All AI agents must follow the **Spec-Kit lifecycle**:

> **Specify → Plan → Tasks → Implement**

## Agent Rules

Every agent MUST obey these rules:

1. **Never generate code without a referenced Task ID**
2. **Never modify architecture without updating `speckit.plan`**
3. **Never propose features without updating `speckit.specify`**
4. **Never change principles without updating `speckit.constitution`**
5. **Every code file must link to its Task and Spec**

## Spec-Kit Workflow

### 1. Constitution (WHY - Principles)

File: `speckit.constitution`

Defines project non-negotiables:
- Architecture values
- Tech stack constraints
- Performance expectations
- Coding standards

### 2. Specify (WHAT - Requirements)

File: `speckit.specify`

Contains:
- User stories
- Acceptance criteria
- Functional requirements
- Non-functional requirements

### 3. Plan (HOW - Architecture)

File: `speckit.plan`

Includes:
- Component breakdown
- Module specifications
- Data flows
- Implementation order

### 4. Tasks (BREAKDOWN - Work Units)

File: `speckit.tasks`

Each task contains:
- Task ID (T-XXX)
- Description
- Preconditions
- Expected outputs
- Spec references
- Time estimate

### 5. Implement (CODE - Execute Tasks)

Write code that:
- References Task IDs
- Follows the Plan exactly
- Includes spec references
- Stops if underspecified

## Agent Behavior

### When Generating Code

Reference tasks in comments:
```python
"""
[Task]: T-001
[From]: speckit.specify §2.1, speckit.plan §3.4
"""
```

### When Proposing Changes

- Architecture change → Update `speckit.plan`
- New feature → Update `speckit.specify`
- New principle → Update `speckit.constitution`
- New task → Update `speckit.tasks`

### What Agents Must Avoid

- Freestyle coding
- Generating missing requirements
- Creating unauthorized tasks
- Ignoring acceptance criteria
- Violating constitution principles

## Hierarchy

When conflicts arise:

**Constitution > Specify > Plan > Tasks**

## Development Session Checklist

Before each session, agents should:

1. Read `speckit.constitution`
2. Review relevant specs
3. Check task assignments
4. Verify no conflicts

## Summary

**The spec is the single source of truth.**

No task = No code.
```
