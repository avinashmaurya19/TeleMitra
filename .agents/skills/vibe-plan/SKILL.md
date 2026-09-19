---
name: vibe-plan
description: >-
  Executes Phase 1 (Planning) of the Vibe Coding Workflow. Use this skill whenever the user says
  "Let's plan <feature>", requests to design or architect a new feature without writing code,
  or asks for a technical breakdown before implementation.
---

# Vibe Coding - Planning Phase Skill

Use this skill to execute the structured planning phase of the Vibe Coding cycle.

## 🎯 Purpose
Analyze feature requirements thoroughly across three perspectives:
1. **Software Architect**: System design, data contracts, dependencies, and Mermaid diagrams.
2. **Software Developer**: Modularity (<500 LOC), class/file design, API routes, and state management.
3. **Product Manager**: User flow, safety checks, child/parent experience, and edge cases.

---

## 📋 Step-by-Step Procedure

### Step 1: Context Ingestion
1. Read [PLANNING.md](file:///Users/avinashmaurya/TeleMitra/PLANNING.md) to understand current architecture, previous feature designs, and conventions.
2. Read [TASK.md](file:///Users/avinashmaurya/TeleMitra/TASK.md) to check existing milestones and roadmap status.
3. Read [PRD.md](file:///Users/avinashmaurya/TeleMitra/PRD.md) to align with product vision and constraints.

### Step 2: Architecture & Technical Design
1. Define the component boundaries (Backend vs. Frontend).
2. Create a **Mermaid diagram** illustrating the flow (e.g. Sequence Diagram for API/Worker interaction or State Diagram for Flutter UI).
3. Specify exact files to be created or modified, ensuring no file will exceed **500 lines of code**.

### Step 3: Update PLANNING.md
1. Append or update the feature plan in [PLANNING.md](file:///Users/avinashmaurya/TeleMitra/PLANNING.md).
2. Clearly document:
   - Feature summary & motivation
   - Architecture & Mermaid diagrams
   - API schemas / database models
   - Frontend UI/Bloc state transitions
   - Child safety considerations

### Step 4: Generate Actionable Checklist in TASK.md
1. Break down the plan into atomic, sequential tasks.
2. Append these tasks to [TASK.md](file:///Users/avinashmaurya/TeleMitra/TASK.md) under the active roadmap step with unchecked boxes (`- [ ]`).

### Step 5: Stop and Present for Review
1. **DO NOT WRITE CODE** during this phase.
2. Present the plan and the proposed task breakdown to the user.
3. Once the user approves, suggest a git commit:
   `git commit -m "docs(planning): plan <feature-name>"`
