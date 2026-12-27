# TaleMitra - Task Tracking & Work Log

> **Real-time task tracking for the Vibe Coding Workflow.**
> Mark items as `[x]` upon completion. Log any discovered items under "Discovered During Work".

---

## 🗺️ Master Roadmap

- [ ] **Step 1: Workspace & Project Scaffolding** *(Scaffold created; Step 1A verification pending)*
  - [x] Project directory structure (`backend/`, `frontend/`, `docker/`, `docs/`, `scripts/`)
  - [x] Docker Compose environment (PostgreSQL, Redis, MinIO)
  - [x] Backend FastAPI skeleton, dependencies, and settings
  - [x] Frontend Flutter skeleton, pubspec dependencies, routing, and design tokens
  - [x] Vibe Coding Workflow setup (Antigravity rules, skills, PLANNING.md, TASK.md, PRD.md)

---

## ⚡ Active Sprint: Step 1A — Foundation Stabilization (2026-12-27)

*Plan in `PLANNING.md`, Part 4. Approved; implementation started. Verification blockers remain.*

- [ ] **1A.1 Git and Flutter scaffold**
  - [x] Correct the broad `lib/` ignore rule and verify Dart source is eligible for Git tracking; preserve dependency lockfile and ignore generated caches/secrets. Verified `git check-ignore`; actual staging/commit left to user.
  - [ ] Initialize Android/iOS targets without overwriting existing application files. Approved plan uses `com.acevertix.talemitra`; `scripts/init_mobile.sh` added, execution blocked by SDK cache permissions.
  - [ ] Resolve Flutter toolchain permissions and verify the app shell. Existing parent route now redirects to welcome until Step 2 auth is available; Dart widget test awaits SDK access.
- [ ] **1A.2 Backend runtime and configuration**
  - [x] Confirm PostgreSQL as the primary database for the scalable MVP (user decision, 2026-12-27). Keep pgvector deferred until required.
  - [ ] Install pinned dependencies in Python 3.11 project-local environment. `backend/.venv` created, but pip could not resolve packages from the available index.
  - [x] Validate database URL derivation/override, local vs Docker settings, safe CORS and environment-only production secrets (settings unit tests and engine import passed using an existing alternate Python 3.14 environment; pinned Python 3.11 verification still pending).
  - [x] Document server-only Gemini API key configuration (optional until Step 3). No actual API key saved or used.
- [ ] **1A.3 Infrastructure and worker**
  - [ ] Verify minimal Celery app and non-AI worker smoke task. Implemented; Celery missing in available test environment.
  - [ ] Verify PostgreSQL, Redis, MinIO, worker and backend connectivity. Docker Compose static config validation passed; Docker daemon unavailable.
  - [ ] Verify automated idempotent MinIO bucket initialization. Implemented initializer and test cases; boto3/botocore not installed in alternate test environment.
- [ ] **1A.4 Testing and documentation**
  - [ ] Complete pytest settings, health and infrastructure smoke tests. Test files added; 12 passed, 4 live infra tests skipped in targeted run; full suite collection blocked by missing Celery/botocore. Ruff/Black not available.
  - [ ] Run Flutter app-shell widget test and `flutter analyze`; test added but both commands blocked by SDK cache permissions.
  - [x] Document reproducible startup instructions and blocked checks in `README.md` and `TASK.md`; suggest checkpoint commit for implemented changes, not final Step 1A closure.

---

## Next Sprint: Step 2 - Database Models & Parent/Child Auth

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
  - [x] Select Google Gemini API as the story text generation provider (2026-12-27; integration pending).
  - [ ] Verify supported Gemini SDK/model and implement backend-only configurable client using `GEMINI_API_KEY` and `GEMINI_MODEL`.
  - [ ] Prompt templates for age-appropriate story generation
  - [ ] Dual-pass safety filter integration
  - [ ] Validate structured story output with Pydantic, handle provider timeouts/quotas and reject invalid/unsafe output.
  - [ ] Celery story generation worker task
  - [ ] Test mocked Gemini responses; perform a small live test only after credential setup and approval.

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
- *2026-12-27*: [x] Audit current implementation against the roadmap and PRD. The backend health endpoint responds with HTTP 200; no domain APIs, models, feature screens, or automated tests exist yet. Flutter static analysis was blocked by SDK cache write permissions; database initialization was blocked by a missing local `asyncpg` dependency.
- [x] *2026-12-27*: Correct the root `.gitignore` rule `lib/` that excludes `frontend/lib/`. Dart source is eligible for tracking; user still needs to stage/commit.
- [ ] *2026-12-27*: Complete and verify the Flutter Android/iOS platform scaffolding, backend dependency installation, and local infrastructure startup. The formerly missing Compose worker module has been implemented; runtime verification is pending.
- [ ] *2026-12-27*: Re-run `bash scripts/init_mobile.sh`, Flutter analysis and tests in the user's local terminal where Flutter SDK cache writes are allowed. Start Docker Desktop; retry pinned Python 3.11 dependency installation (or build the Docker backend), run full pytest and opt-in infrastructure tests. The referenced Celery module and MinIO initializer now exist but live verification remains outstanding.
- [ ] *2026-12-27*: PostgreSQL runtime recheck: Docker socket access is denied in the coding environment. From the user's terminal, copy `docker/.env.example` to `docker/.env` if absent, start the PostgreSQL Compose service and confirm its health before running migrations. No live database connection has been verified yet.
