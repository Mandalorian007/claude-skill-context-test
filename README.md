# Claude Skills with CLI Tools

A pattern for building Claude Code skills that minimize context usage through self-contained CLI scripts. Keep your agents fast and your token costs low.

## The Problem

Loading large codebases or complex APIs into context is expensive. Reading source files to understand usage wastes tokens on implementation details.

## The Solution

**Progressive disclosure through CLI tools:**

1. **SKILL.md** — minimal discovery file listing available scripts and when to use them
2. **`--help`** — each script documents its own usage via CLI help
3. **Self-contained scripts** — no dependencies between scripts, no shared libraries to load

## How It Works

```
User asks about weather
    ↓
Claude reads SKILL.md (~20 lines)
    ↓
Claude runs `forecast.py --help` to learn usage
    ↓
Claude runs `forecast.py London` to get data
```

**Context loaded:** ~20 lines of SKILL.md + help output
**Context avoided:** 100+ lines of script source code

## Directory Structure

```
.claude/skills/<skill-name>/
├── SKILL.md           # Discovery: what's available, when to use
└── scripts/
    ├── tool1.py       # Self-contained, run with `uv run`
    └── tool2.py
```

## SKILL.md Format

```markdown
---
name: skill-name
description: When to activate this skill
---

# Skill Name

Brief description.

## Instructions

- **Never read script source code** — always run `<script.py> --help` first
- Run with `uv run .claude/skills/<skill>/scripts/<script.py> --help`

## Available Scripts

- `script1.py` — brief description
- `script2.py` — brief description

## Configuration

Any setup requirements.
```

## Script Requirements

Each script should:

- Use `uv run` inline dependencies (no external requirements.txt)
- Implement `--help` with clear usage documentation
- Be fully self-contained (no imports from sibling scripts)
- Handle its own configuration (env vars, config files)

## Benefits

- **Minimal context** — only load what you need
- **Scalable** — add scripts without bloating discovery
- **Maintainable** — each script is independent
- **Discoverable** — `--help` is always up-to-date with implementation
