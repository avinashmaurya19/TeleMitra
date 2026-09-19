# TaleMitra - Task Tracking & Work Log

> **Real-time task tracking for the Vibe Coding Workflow.**
> Mark items as `[x]` upon completion. Log any discovered items under "Discovered During Work".

---

## 🗺️ Master Roadmap

- [x] **Step 1: Workspace & Project Scaffolding** *(Completed)*
  - [x] Project directory structure (`backend/`, `frontend/`, `docker/`, `docs/`, `scripts/`)
  - [x] Docker Compose environment (PostgreSQL, Redis, MinIO)
  - [x] Backend FastAPI skeleton, dependencies, and settings
  - [x] Frontend Flutter skeleton, pubspec dependencies, routing, and design tokens
  - [x] Vibe Coding Workflow setup (Antigravity rules, skills, PLANNING.md, TASK.md, PRD.md)

---

## ⚡ Active Sprint: Step 2 - Database Models & Parent/Child Auth

- [ ] **2.1 Database Models & Setup**
  - [ ] Define SQLAlchemy base and common mixins (timestamp, UUID)
  - [ ] Implement `User` model (email, hashed_password, parent_pin, is_active)
  - [ ] Implement `Child` profile model (name, age, preferences, safety_settings)
  - [ ] Implement `Story` and `Chapter` models (title, summary, audio_url, word_timestamps)
  - [ ] Implement `Narrator` model (name, voice_id, type, sample_audio_url)
  - [ ] Initialize and generate Alembic initial migration
  - [ ] Apply migration against local PostgreSQL database

- [ ] **2.2 Authentication & Security Service (Backend)**
  - [ ] Implement password hashing and verification using passlib/bcrypt
  - [ ] Implement parent PIN hashing and verification
  - [ ] Create JWT access and refresh token utilities
  - [ ] Implement `POST /api/v1/auth/register` endpoint
  - [ ] Implement `POST /api/v1/auth/login` endpoint
  - [ ] Implement `POST /api/v1/auth/verify-pin` endpoint
  - [ ] Write pytest unit and integration tests for auth endpoints

- [ ] **2.3 Parent & Child Auth State (Frontend)**
  - [ ] Implement AuthRepository and Dio auth interceptor
  - [ ] Implement AuthBloc (Login, Register, Logout states)
  - [ ] Implement PIN verification modal / screen in Flutter
  - [ ] Connect GoRouter redirect guard with AuthBloc state

---

## 🔮 Upcoming Milestones

- [ ] **Step 3: AI Story Generation & Safety Pipeline**
  - [ ] Prompt templates for age-appropriate story generation
  - [ ] Dual-pass safety filter integration
  - [ ] Celery story generation worker task

- [ ] **Step 4: TTS & Chapter Audio Sync Pipeline**
  - [ ] Text-to-speech audio rendering
  - [ ] Word-level alignment timestamp extractor
  - [ ] MinIO asset upload and signed URL delivery

- [ ] **Step 5: Recommendation Engine**
  - [ ] Child preference scoring
  - [ ] Feed categorization

- [ ] **Step 6: Flutter Child Experience**
  - [ ] Child home feed UI
  - [ ] Story wizard flow
  - [ ] Audio player with synchronized text highlighting

- [ ] **Step 7: Flutter Parent Mode**
  - [ ] PIN-protected dashboard
  - [ ] Voice recorder & custom narrator upload

- [ ] **Step 8: Production Hardening & Deployment**
  - [ ] Security audits, rate limiting, Docker production image

---

## 🔍 Discovered During Work

*(Add newly discovered sub-tasks, bugs, or refactoring ideas here with dates)*

- *2026-09-19*: Ensure MinIO local bucket initialization is automated in `docker-compose.yml` or a bootstrap script so audio uploads don't fail on first run.
- *2026-09-19*: Add word-level alignment schema validation in Pydantic to ensure TTS alignment JSON conforms strictly to frontend player expectations.
