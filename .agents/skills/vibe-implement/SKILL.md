---
name: vibe-implement
description: >-
  Executes Phase 2 (Implementation) of the Vibe Coding Workflow. Use this skill when the user approves
  a plan and asks to start coding, implement tasks from TASK.md, or build a planned feature.
---

# Vibe Coding - Implementation Phase Skill

Use this skill to execute disciplined, modular code implementation following an approved plan.

## 🎯 Purpose
Transform planned specifications from [PLANNING.md](file:///Users/avinashmaurya/TeleMitra/PLANNING.md) and [TASK.md](file:///Users/avinashmaurya/TeleMitra/TASK.md) into clean, production-grade code adhering to strict project standards.

---

## 📋 Step-by-Step Procedure

### Step 1: Read the Next Task
1. Inspect [TASK.md](file:///Users/avinashmaurya/TeleMitra/TASK.md) to locate the next active unchecked task (`- [ ]`).
2. Verify understanding against the design in [PLANNING.md](file:///Users/avinashmaurya/TeleMitra/PLANNING.md).

### Step 2: Implement with Strict Modularity
1. Follow [.agents/rules/technical.md](file:///Users/avinashmaurya/TeleMitra/.agents/rules/technical.md) and [.agents/rules/standard.md](file:///Users/avinashmaurya/TeleMitra/.agents/rules/standard.md).
2. **File Size Check**: Ensure every new or modified file stays well under **500 lines of code**. If a file grows close to 500 lines, extract helper classes, sub-widgets, or domain services into dedicated files.
3. Backend: Use Pydantic v2 schemas, async SQLAlchemy 2.0 sessions, and Celery tasks for heavy operations.
4. Frontend: Keep widgets presentation-only and use Bloc/Cubit for all state transitions and network requests.

### Step 3: Handle Corrections & Learnings
1. If any mistake is made, or if the user corrects an implementation choice, fix the code immediately.
2. **Crucial**: Record the mistake and its solution under the "Mistakes Made & Learned Corrections" section of [.agents/rules/things-to-avoid.md](file:///Users/avinashmaurya/TeleMitra/.agents/rules/things-to-avoid.md).

### Step 4: Checkpoint & Git Commit
1. Verify the code compiles/runs cleanly without syntax errors.
2. Suggest an atomic git commit following Conventional Commits (e.g. `feat(api): ...`).
3. Proceed to Phase 3 (Testing).
