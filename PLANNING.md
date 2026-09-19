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
        LLM["Gemini / OpenAI API"]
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
    participant LLM as LLM (Gemini/OpenAI)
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
1. **Step 1: Workspace & Project Scaffolding** *(Completed)*: Folder structure, Docker setup, design tokens, configuration.
2. **Step 2: Database Models & Parent/Child Auth** *(In Progress)*: SQLAlchemy models, Alembic migrations, JWT auth, PIN verification.
3. **Step 3: AI Story Generation & Safety Pipeline**: StoryPlanner, safety filters, prompt templates.
4. **Step 4: TTS & Chapter Audio Sync Pipeline**: Audio synthesis, word-level alignment, MinIO storage.
5. **Step 5: Recommendation Engine**: Age, genre, mood scoring.
6. **Step 6: Flutter Child Experience**: Home feed, Wizard, Audio Player with sync text.
7. **Step 7: Flutter Parent Mode**: Protected PIN gate, dashboard, voice recorder.
8. **Step 8: Production Hardening & Deployment**: Security audit, Docker production builds, CI/CD.
