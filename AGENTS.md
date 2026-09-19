# TaleMitra - Vibe Coding Workflow

This repository follows the **Vibe Coding Workflow**, an iterative development process that prioritizes structured planning, disciplined implementation, thorough testing, and real-time documentation.

---

## 🔁 The 4-Phase Vibe Coding Cycle

Whenever working on features or tasks in this codebase, you must follow this 4-phase lifecycle:

```mermaid
graph LR
    P[1. Plan Phase] --> I[2. Implementation Phase]
    I --> T[3. Test Phase]
    T --> D[4. Document Phase]
    D --> P
```

### 1. 📋 Planning Phase
- **Trigger**: When the user says *"Let's plan `<feature>`, don't code yet"* or asks to design a new capability.
- **Actions**:
  1. Always read [PLANNING.md](file:///Users/avinashmaurya/TeleMitra/PLANNING.md) and [TASK.md](file:///Users/avinashmaurya/TeleMitra/TASK.md) first.
  2. Analyze architecture from three perspectives: **Software Architect**, **Software Developer**, and **Product Manager**.
  3. Include Mermaid diagrams for data flow, state transitions, or component interaction.
  4. Write the technical plan into [PLANNING.md](file:///Users/avinashmaurya/TeleMitra/PLANNING.md).
  5. Break down the plan into small, actionable checklist items and append them to [TASK.md](file:///Users/avinashmaurya/TeleMitra/TASK.md).
  6. **Do not write any implementation code until the plan is approved by the user.**
  7. Prompt the user for git commit after plan approval.

### 2. 💻 Implementation Phase
- **Trigger**: User approves the plan and commands *"Start coding"*.
- **Actions**:
  1. Pick the next active item from [TASK.md](file:///Users/avinashmaurya/TeleMitra/TASK.md).
  2. Adhere strictly to `.agents/rules/technical.md` and `.agents/rules/standard.md`.
  3. **Strict Modularity**: Never create a file longer than **500 lines of code**. Refactor into submodules or helper files when approaching this threshold.
  4. If a mistake is made or corrected by the user, immediately record it in [.agents/rules/things-to-avoid.md](file:///Users/avinashmaurya/TeleMitra/.agents/rules/things-to-avoid.md).
  5. Run, verify, and prompt the user for git commit upon completing atomic milestones.

### 3. 🧪 Test Phase
- **Trigger**: After code implementation or refactoring.
- **Actions**:
  1. Test backend code using `pytest` (`backend/tests/unit` and `backend/tests/integration`).
  2. Test frontend code using `flutter test` (`frontend/test/`).
  3. Verify against user acceptance criteria, edge cases, and safety checks.
  4. Prompt the user for git commit.

### 4. 📝 Document Phase
- **Trigger**: Once testing passes.
- **Actions**:
  1. Mark the completed item as `[x]` in [TASK.md](file:///Users/avinashmaurya/TeleMitra/TASK.md).
  2. Log any new subtasks, technical debt, or follow-ups discovered in the **"Discovered During Work"** section of [TASK.md](file:///Users/avinashmaurya/TeleMitra/TASK.md).
  3. Update API documentation (OpenAPI / docstrings) and project READMEs if applicable.
  4. Suggest a Conventional Commit message (e.g. `feat(story): ...`, `test(api): ...`).

---

## 📚 Workspace Rules Reference
- [awareness.md](file:///Users/avinashmaurya/TeleMitra/.agents/rules/awareness.md): Context tracking, file size limits (<500 LOC), and task logging.
- [project-structure.md](file:///Users/avinashmaurya/TeleMitra/.agents/rules/project-structure.md): Monorepo structure, folder responsibilities.
- [technical.md](file:///Users/avinashmaurya/TeleMitra/.agents/rules/technical.md): Technical standards for FastAPI, SQLAlchemy 2.0, Celery, and Flutter Bloc.
- [standard.md](file:///Users/avinashmaurya/TeleMitra/.agents/rules/standard.md): Code style, commit conventions, error responses.
- [things-to-avoid.md](file:///Users/avinashmaurya/TeleMitra/.agents/rules/things-to-avoid.md): Prohibited practices and user correction log.
