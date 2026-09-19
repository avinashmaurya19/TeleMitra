---
name: vibe-test
description: >-
  Executes Phase 3 (Testing) of the Vibe Coding Workflow. Use this skill when testing code, running
  unit or integration test suites, verifying functionality against acceptance criteria, or validating design fidelity.
---

# Vibe Coding - Test Phase Skill

Use this skill to systematically test and verify implemented features.

## 🎯 Purpose
Ensure that new or modified code meets quality standards, passes automated tests, and handles edge cases without regressions.

---

## 📋 Step-by-Step Procedure

### Step 1: Run Automated Tests
1. **Backend Tests**:
   - Run unit tests:
     `pytest backend/tests/unit`
   - Run integration tests:
     `pytest backend/tests/integration`
   - Run linter / type checks:
     `ruff check backend/app`
2. **Frontend Tests**:
   - Run unit & widget tests:
     `flutter test` (from `frontend/` directory)
   - Run analyzer:
     `flutter analyze` (from `frontend/` directory)

### Step 2: Verify Functional Requirements
1. Check each acceptance criterion defined in the feature plan within [PLANNING.md](file:///Users/avinashmaurya/TeleMitra/PLANNING.md).
2. Validate safety mechanisms (e.g. child safety filter rejects inappropriate prompts).
3. Test edge cases (network timeouts, empty data states, invalid inputs).

### Step 3: Checkpoint & Git Commit
1. If tests fail, investigate the root cause, fix the issue, and record any anti-patterns in [.agents/rules/things-to-avoid.md](file:///Users/avinashmaurya/TeleMitra/.agents/rules/things-to-avoid.md).
2. Once tests pass, suggest a commit:
   `git commit -m "test(<scope>): verify <feature-name>"`
3. Proceed to Phase 4 (Document).
