# Things to Avoid & Lessons Learned

This file documents anti-patterns, forbidden practices, and specific mistakes made during development.
**Rule**: Whenever a developer correction or bug fix is made, document the mistake and the correct approach in the **"Mistakes Made & Learned Corrections"** section below.

---

## 🚫 Prohibited Architectural Anti-Patterns

### 1. File Length & Modularity
- **NEVER create or allow a file to exceed 500 lines of code.**
  - If a file approaches 500 lines, immediately break it down into modular subcomponents, helper services, or separate domain files.
- **Do not create "god" objects or monolithic classes.** Keep classes single-responsibility.

### 2. Backend (FastAPI & Async)
- **NO synchronous blocking calls** (`time.sleep`, `requests.get`, synchronous file operations) inside `async def` route handlers or services.
- **NO raw SQL query strings** when SQLAlchemy ORM or query builder can be used.
- **NO leaking sensitive keys or tokens** in code, git commits, or logs. Always use `app.core.config.settings`.
- **NO skipping the Child Safety Moderation pipeline.** All user prompts and generated story texts must pass through safety filtering before storage or transmission.
- **NO synchronous execution of heavy AI/TTS workloads in HTTP requests.** Always dispatch to Celery background tasks.

### 3. Frontend (Flutter)
- **NO business logic in Flutter Widgets.** Widgets must only trigger Bloc events and render states.
- **NO unhandled async gaps** in Flutter callbacks (always check `mounted` before using `context` across async gaps).
- **NO hardcoded string colors or styles.** Always use `AppColors` and `AppTheme` tokens.
- **NO direct navigation without GoRouter.** Always use declarative routes and path constants.

---

## 📝 Mistakes Made & Learned Corrections

*(Add new corrections below whenever an error is identified and fixed during pair programming)*

### Example Entry:
- **Mistake**: Calling external AI API synchronously inside a route handler, causing worker thread starvation.
- **Correction**: Dispatched the story generation task to Celery via Redis and returned a task ID for polling/WebSocket progress updates.
