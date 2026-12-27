# TaleMitra - System Planning & Architecture Document

> **Comprehensive Multi-Angle Analysis: Software Architect, Software Developer, and Product Manager**

---

## 🏛️ Part 1: Software Architect Perspective

### 1.1 High-Level Architecture Overview
TaleMitra is designed as a distributed, event-driven storytelling platform tailored for high responsiveness, content safety, and low-latency audio delivery.

```mermaid
graph TB
    subgraph Mobile_Client["Flutter Mobile Client (iOS & Android)"]
        UI["UI Layer (Widgets & Pages)"]
        Bloc["State Layer (Bloc / Cubit)"]
        Audio["Audio Engine (just_audio)"]
        Cache["Local Storage (SecureStorage/Prefs)"]
    end

    subgraph API_Gateway["FastAPI Gateway"]
        Auth["Auth & PIN Gate"]
        Router["API v1 Endpoints"]
        Safety["Safety Moderation Service"]
    end

    subgraph Async_Engine["Asynchronous Processing (Celery & Redis)"]
        Queue["Redis Task Queue"]
        WorkerStory["Story Generation Worker"]
        WorkerTTS["TTS & Audio Alignment Worker"]
    end

    subgraph AI_Services["AI & Speech Infrastructure"]
        LLM["Google Gemini API"]
        TTS["TTS Engine (ElevenLabs / EdgeTTS)"]
    end

    subgraph Storage_Layer["Data & Persistence"]
        DB[(PostgreSQL)]
        BlobStorage[(MinIO / S3 Object Storage)]
    end

    UI --> Bloc
    Bloc --> Router
    Bloc --> Audio
    Audio --> BlobStorage
    Router --> Auth
    Router --> Safety
    Router --> DB
    Router --> Queue
    Queue --> WorkerStory
    Queue --> WorkerTTS
    WorkerStory --> LLM
    WorkerStory --> Safety
    WorkerTTS --> TTS
    WorkerTTS --> BlobStorage
    WorkerStory --> DB
    WorkerTTS --> DB
```

### 1.2 Asynchronous Story Generation & Synchronization Pipeline
Story generation requires heavy computational tasks (multi-chapter text synthesis, child safety verification, audio synthesis, and word-level alignment). To prevent HTTP gateway timeouts, the generation lifecycle is decoupled via Celery and Redis.

```mermaid
sequenceDiagram
    autonumber
    actor Child as Child / Parent
    participant App as Flutter App
    participant API as FastAPI Backend
    participant Redis as Redis Queue
    participant Worker as Celery Worker
    participant LLM as Google Gemini API
    participant Safety as Safety Service
    participant TTS as TTS Engine
    participant S3 as MinIO / S3 Storage
    participant DB as PostgreSQL

    Child->>App: Tap "Create Story" (Theme, Character, Mood)
    App->>API: POST /api/v1/stories/create
    API->>Safety: Sanitize & Validate Prompt
    Safety-->>API: Prompt Approved
    API->>DB: Insert Story Record (Status: PENDING)
    API->>Redis: Enqueue Story Generation Task
    API-->>App: Return Story ID (Status: PENDING)
    
    Redis->>Worker: Consume Task
    Worker->>LLM: Generate Multi-Chapter Story JSON
    LLM-->>Worker: Story Chapters Text
    Worker->>Safety: Moderate Story Output
    Safety-->>Worker: Content Safe
    
    loop For each Chapter
        Worker->>TTS: Synthesize Audio & Word Timestamps
        TTS-->>Worker: Audio Stream & Alignment Data
        Worker->>S3: Upload Audio file (.mp3)
        Worker->>DB: Save Chapter text, audio_url, word_timestamps
    end
    
    Worker->>DB: Update Story Status: COMPLETED
    App->>API: GET /api/v1/stories/{id}
    API-->>App: Story Ready with Chapters & Sync Timestamps
    App->>Child: Play Audio & Highlight Synchronized Words
```

### 1.3 Database Entity-Relationship Concept

**Database decision (2026-12-27):** The user confirmed PostgreSQL as the primary database for the scalable MVP, rather than introducing SQLite as a prototype database. The local Compose stack uses PostgreSQL 16 with a persistent volume, SQLAlchemy async sessions and Alembic migrations. Keep pgvector optional until a recommendation or retrieval use case warrants it; scalability will also depend on schema design, indexing, connection management and deployment resources.

- **User (Parent)**: Root account managing subscription, global credentials, and security PIN.
- **Child**: Child profiles with age group, reading pace, preferred themes, and safety filters.
- **Story**: Stores title, summary, cover image, status (`PENDING`, `GENERATING`, `COMPLETED`, `FAILED`).
- **Chapter**: Belongs to a story. Contains text content, audio URL, duration, and word-level alignment JSON.
- **Narrator**: Pre-configured or custom voice profiles with voice IDs and pitch/speed settings.

---

## 💻 Part 2: Software Developer Perspective

### 2.1 Backend Implementation Guidelines (FastAPI & SQLAlchemy)
1. **Async Discipline**: All route handlers and database queries must use `AsyncSession` with SQLAlchemy 2.0 query syntax:
   ```python
   stmt = select(Story).where(Story.id == story_id)
   result = await session.execute(stmt)
   story = result.scalar_one_or_none()
   ```
2. **Pydantic Validation**: Every request and response must have a dedicated Pydantic model under `backend/app/schemas/`.
3. **Strict Modularity & File Size**:
   - Every file must remain under **500 lines of code**.
   - If `app/api/v1/endpoints/stories.py` approaches 500 lines, extract helper endpoints into `story_chapters.py` or `story_reviews.py`.
4. **Child Safety Pipeline Integration**:
   - Never call LLM APIs directly from route handlers. All generation calls must go through `app.services.ai.story_generator` and `app.services.safety.safety_checker`.

### 2.2 Frontend Implementation Guidelines (Flutter & Clean Architecture)
1. **Separation of Presentation & Business Logic**:
   - Widgets are strictly presentational.
   - Bloc events trigger API actions; Bloc states drive UI rebuilds.
2. **Synchronized Text Highlighting**:
   - `just_audio` emits current audio position stream (`positionStream`).
   - Chapter reading widget matches position stream against word timestamp intervals (`[start_ms, end_ms]`) to highlight the active word smoothly without triggering full-page rebuilds.
3. **Route Protection**:
   - GoRouter guards protect `/parent-mode` routes. Access requires valid parent session authentication or PIN entry.

---

## 🎯 Part 3: Product Manager Perspective

### 3.1 User Experience & Interaction Loop

```mermaid
stateDiagram-v2
    [*] --> Splash
    Splash --> ChildHome: Default Active Profile
    Splash --> ParentAuth: First Launch / Logged Out

    state ChildExperience {
        ChildHome --> StoryWizard: "Create New Story"
        StoryWizard --> StoryPlayer: Story Ready
        ChildHome --> StoryPlayer: "Pick from Library"
        StoryPlayer --> ChildHome: Story Finished / Back
    }

    state ParentExperience {
        ChildHome --> PINGate: Tap "Parent Zone"
        PINGate --> ParentDashboard: PIN Verified
        PINGate --> ChildHome: Cancel / Failed
        ParentDashboard --> VoiceRecorder: "Record My Voice"
        ParentDashboard --> SafetyControls: "Adjust Age/Filters"
        ParentDashboard --> ChildHome: Exit Parent Zone
    }
```

### 3.2 Roadmap & Milestones Alignment
1. **Step 1: Workspace & Project Scaffolding** *(Scaffold created; verification pending)*: Folder structure, Docker setup, design tokens, configuration. Complete Step 1A below before starting Step 2.
2. **Step 2: Database Models & Parent/Child Auth** *(Next, after Step 1A)*: SQLAlchemy models, Alembic migrations, JWT auth, PIN verification.
3. **Step 3: AI Story Generation & Safety Pipeline**: StoryPlanner, safety filters, prompt templates.
4. **Step 4: TTS & Chapter Audio Sync Pipeline**: Audio synthesis, word-level alignment, MinIO storage.
5. **Step 5: Recommendation Engine**: Age, genre, mood scoring.
6. **Step 6: Flutter Child Experience**: Home feed, Wizard, Audio Player with sync text.
7. **Step 7: Flutter Parent Mode**: Protected PIN gate, dashboard, voice recorder.
8. **Step 8: Production Hardening & Deployment**: Security audit, Docker production builds, CI/CD.

---

## Part 4: Step 1A — Foundation Stabilization (2026-12-27)

**Status:** Approved; implementation in progress. Git ignore rules, configuration, storage initialization, worker scaffolding and baseline test files are implemented. Mobile platform generation, pinned Python dependency installation, complete tests and live infrastructure verification are blocked by the local environment; see `TASK.md`. The user has selected Google Gemini API for story text generation; TTS remains a separate provider decision.

### 4.1 Software Architect — Baseline and boundaries

Establish a reproducible local development environment before adding domain models or authentication. Use Python 3.11 in a project-local virtual environment or the existing Python 3.11 Docker image, PostgreSQL for persistence, Redis for the Celery broker and result backend, MinIO for media, and Flutter for Android/iOS. Keep the existing `/health` endpoint as a process liveness check; verify dependency readiness separately rather than claiming that liveness proves database or worker connectivity.

```mermaid
flowchart LR
    F[Flutter app shell] --> H[FastAPI health endpoint]
    H --> C[Backend configuration]
    C --> P[(PostgreSQL)]
    C --> R[(Redis)]
    R --> W[Celery worker]
    W --> M[(MinIO media bucket)]
    W -. Step 3 .-> G[Gemini API]
    E[Server-only environment] --> C
    E --> W
```

The infrastructure must initialize without an AI API key. No story creation, database domain schemas, protected parent functionality, or paid provider calls are in scope for Step 1A. Database models and migrations remain Step 2; the Gemini client and story contracts remain Step 3.

### 4.2 Software Developer — Atomic implementation plan

| Milestone | Planned files / changes | Acceptance criteria |
| --- | --- | --- |
| A. Git and mobile scaffold | `.gitignore`, `frontend/lib/`, `frontend/pubspec.lock`, generated `frontend/android/`, `frontend/ios/`, mobile project metadata | Existing Dart source is preserved and no longer ignored; generated mobile targets can be built with the installed supported SDK; secrets, caches and build output remain ignored. Proposed organization identifier: `com.acevertix` (confirm before creating the platform projects). |
| B. Configuration and Python runtime | `backend/app/core/config.py`, `backend/app/db/session.py`, `backend/requirements.txt`, `backend/.env.example`, `docker/.env.example` | Project-local Python 3.11 dependencies install; database URL derives correctly or honors an explicit override; local/container hostnames are documented; no wildcard CORS with credentials or production-ready default secrets; placeholder Gemini credentials are optional for startup. |
| C. Infrastructure and worker | `docker/docker-compose.yml`, `backend/app/workers/celery_app.py`, `backend/app/workers/tasks/`, optional MinIO initialization script in `scripts/` | Postgres and Redis become healthy, MinIO bucket initialization is repeatable, backend starts, worker connects and handles a trivial non-AI smoke task. No external story or TTS calls. |
| D. Baseline tests and developer docs | `backend/tests/unit/test_settings.py`, `backend/tests/integration/test_health.py`, infrastructure smoke tests, `frontend/test/app_smoke_test.dart`, `README.md` | Run pytest unit/integration checks, Flutter analysis and tests, and document verified commands and any environment blockers. Confirm the existing welcome screen without requiring network-loaded fonts in tests. |

Keep application source files below 500 lines. Preserve the app name, Dart feature layout, current routing and design tokens. Do not overwrite existing user files when generating platform scaffolding. Do not change global Python installations, SDK permissions or Docker volumes; if toolchain access is blocked, ask the user to perform the specific local step rather than treating it as verified.

### 4.3 Product Manager — Completion gate

The outcome is a launchable application shell and a stable, testable backend, not an MVP. Show the existing welcome screen; do not introduce a misleading functional parent screen or expose sensitive data. Confirm failures are diagnosable and no API keys are needed for development smoke tests. After verification, update `TASK.md` with actual results, document any remaining blockers, and request a commit before Step 2.

### 4.4 Gemini story generation decision (Step 3)

- **Selected provider:** Google Gemini API for original, age-appropriate story text. Keep `GEMINI_API_KEY` in backend/worker environment only, never Flutter, Git, logs or API responses. The key is not required until the Gemini integration milestone.
- **Model/SDK:** Make the model configurable (`GEMINI_MODEL`). At Step 3, verify the supported Google SDK, model availability, pricing/quota and structured response support using official documentation before selecting and pinning a version. Do not make provider calls in Step 1A.
- **Flow:** Authenticated request -> pre-generation input moderation -> Celery worker -> Gemini structured output -> Pydantic schema validation -> post-generation moderation -> persist approved story and chapters -> return story status. Reject or safely fail invalid, blocked, or unsafe output before child delivery. Send only necessary non-identifying story preferences to Gemini, not child names or account identifiers.
- **Reliability:** Test with mocked provider responses by default; explicitly authorize a small live integration test when credentials are configured. Plan timeouts, bounded retries, quota handling and safe failure states. Gemini text generation does not determine the TTS provider.

```mermaid
sequenceDiagram
    participant App as Flutter
    participant API as FastAPI
    participant Safe as Safety service
    participant Worker as Celery worker
    participant Gemini as Google Gemini API
    participant DB as PostgreSQL
    App->>API: Story preferences (Step 3)
    API->>Safe: Validate age and prompt
    Safe-->>API: Approved or rejected
    API->>DB: Create pending story if approved
    API->>Worker: Enqueue story ID
    API-->>App: Pending status
    Worker->>Gemini: Generate structured story
    Gemini-->>Worker: Story response
    Worker->>Safe: Validate schema and moderate content
    alt Safe and valid
        Worker->>DB: Persist approved text and chapters
    else Invalid or unsafe
        Worker->>DB: Mark failed without unsafe content
    end
```
