# TaleMitra Monorepo Project Structure

This project is structured as a full-stack monorepo comprising a Python FastAPI backend and a Flutter mobile frontend:

```text
TeleMitra/
├── .agents/
│   ├── rules/          # Workspace rules (awareness, structure, technical, standards, things-to-avoid)
│   └── skills/         # Antigravity workflow skills (vibe-plan, vibe-implement, vibe-test, vibe-document)
├── backend/            # Python 3.11+, FastAPI, SQLAlchemy 2.0 Async, Celery, Redis
│   ├── alembic/        # Database schema migrations
│   │   └── versions/   # Individual migration revisions
│   ├── app/
│   │   ├── api/        # REST endpoints (versioned under v1/)
│   │   │   └── v1/     # v1 route handlers & router aggregation
│   │   ├── core/       # Global settings, security (JWT/bcrypt), logging
│   │   ├── db/         # SQLAlchemy async engine, session factory, base model
│   │   ├── models/     # SQLAlchemy ORM entities (User, Child, Story, Narrator, etc.)
│   │   ├── schemas/    # Pydantic v2 schemas for request/response validation
│   │   ├── services/   # Business logic domain services:
│   │   │   ├── ai/             # Story generation via Gemini / OpenAI
│   │   │   ├── safety/         # Child safety moderation & prompt sanitization
│   │   │   ├── tts/            # Text-to-speech synthesis & word-alignment
│   │   │   ├── recommendations/# Age/mood recommendation scoring
│   │   │   └── storage/        # MinIO / S3 asset persistence
│   │   └── workers/    # Celery tasks for asynchronous generation & audio rendering
│   │       └── tasks/  # Background tasks (story_tasks, audio_tasks)
│   ├── requirements.txt# Backend dependencies
│   └── tests/          # Pytest test suite (unit/ and integration/)
├── frontend/           # Flutter 3.16+ Mobile App (iOS & Android)
│   ├── assets/         # Icons, images, sounds
│   ├── lib/
│   │   ├── core/       # Core infrastructure:
│   │   │   ├── constants/      # App colors, dimensions, strings
│   │   │   ├── network/        # Dio client, interceptors, error handling
│   │   │   ├── router/         # GoRouter configuration & route guards
│   │   │   ├── storage/        # FlutterSecureStorage & SharedPreferences
│   │   │   ├── theme/          # AppTheme, typography, child-friendly color palettes
│   │   │   └── utils/          # Formatting, validators, helpers
│   │   ├── features/   # Clean Architecture feature modules:
│   │   │   ├── auth/           # Parent login, signup, PIN setup
│   │   │   ├── onboarding/     # Child profile onboarding
│   │   │   ├── home/           # Child home feed, shelves, categories
│   │   │   ├── story_create/   # Guided story creation wizard
│   │   │   ├── story_player/   # Audio player with synchronized text highlighting
│   │   │   ├── narrators/      # Narrator library & custom voice cloning
│   │   │   ├── library/        # Favorites, history, downloaded stories
│   │   │   └── parent_mode/    # PIN-gated parent dashboard & safety controls
│   │   └── main.dart   # App entrypoint
│   └── test/           # Unit, widget, and bloc tests
├── docker/             # Docker Compose for local infra (PostgreSQL, Redis, MinIO)
├── docs/               # Architecture diagrams and specifications
├── scripts/            # Seed data and database management scripts
├── PLANNING.md         # Central architecture, system designs, and feature plans
├── TASK.md             # Active sprint tasks and work tracking
└── PRD.md              # Product Requirements Document
```

### 🎯 Key Structural Guidelines
1. **Separation of Concerns**: Never place database queries or external API calls inside route endpoints—always delegate to domain services (`app/services/`).
2. **Flutter Clean Architecture**: Keep `features/` decoupled. Features should contain their own `presentation/` (widgets, blocs), `domain/` (entities, use cases), and `data/` (repositories, models) where appropriate.
3. **Monorepo Discipline**: Backend and frontend codebases are maintained together. Any API contract changes in `backend/app/schemas/` must be immediately coordinated with `frontend/lib/core/network/` models.
