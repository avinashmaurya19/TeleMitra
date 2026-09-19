---
name: vibe-document
description: >-
  Executes Phase 4 (Documentation & Task Wrap-Up) of the Vibe Coding Workflow. Use this skill when
  a feature or task is finished, to mark items complete in TASK.md, record discovered tasks,
  and update documentation and READMEs.
---

# Vibe Coding - Document Phase Skill

Use this skill to complete the task lifecycle, update tracking documents, and record documentation.

## 🎯 Purpose
Maintain living documentation, ensure [TASK.md](file:///Users/avinashmaurya/TeleMitra/TASK.md) reflects real progress, and capture technical debt or follow-up items immediately.

---

## 📋 Step-by-Step Procedure

### Step 1: Update TASK.md
1. Locate the completed task in [TASK.md](file:///Users/avinashmaurya/TeleMitra/TASK.md) and mark it done:
   `- [x] <task description>`
2. Check if any new subtasks, edge cases, or refactoring opportunities were discovered during development.
3. If discovered, add them immediately under the **"Discovered During Work"** section of [TASK.md](file:///Users/avinashmaurya/TeleMitra/TASK.md) with today's date and a clear description.

### Step 2: Update Documentation
1. **API Documentation**: Ensure docstrings and Pydantic schema descriptions are updated so FastAPI's `/api/v1/docs` is accurate.
2. **Architecture / README**: If the feature altered system structure, update the corresponding section in [PLANNING.md](file:///Users/avinashmaurya/TeleMitra/PLANNING.md) or [README.md](file:///Users/avinashmaurya/TeleMitra/README.md).

### Step 3: Git Commit & Handoff
1. Suggest a final Conventional Commit for the completed milestone:
   `git commit -m "docs(<scope>): mark <task> as completed and update docs"`
2. Summarize completed work and inform the user of the next ready item in [TASK.md](file:///Users/avinashmaurya/TeleMitra/TASK.md).
