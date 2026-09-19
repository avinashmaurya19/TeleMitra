# Technical Standards & Stack Guidelines

## 🐍 Backend (FastAPI + Python 3.11+)

### 1. Framework & Async Standards
- Use **FastAPI** with async def handlers for all I/O-bound endpoints.
- Database access **must** use asynchronous SQLAlchemy sessions (`AsyncSession`) with `async_sessionmaker`.
- Never execute blocking synchronous code (e.g. synchronous `requests`, `time.sleep()`) in async endpoints. Use `httpx.AsyncClient` and `asyncio.sleep()`.

### 2. Validation & Schemas (Pydantic v2)
- All request and response payloads must be validated using **Pydantic v2** (`BaseModel`, `Field`, `ConfigDict`).
- Never return raw SQLAlchemy models from API routes. Always serialize through response schemas.
- Enable `from_attributes = True` on schemas reading from ORM objects.

### 3. Database & Migrations
- Use **SQLAlchemy 2.0** syntax: `select()`, `insert()`, `update()`, `delete()`. Avoid legacy query syntax (e.g. `session.query()`).
- All database modifications must be managed via **Alembic** migrations (`alembic revision --autogenerate -m "..."`).
- Models must inherit from the shared `Base` class in `app.db.base`.

### 4. Background Workers & AI Pipelines
- Long-running tasks (story generation, TTS audio synthesis, voice processing) **must** run asynchronously in **Celery** workers backed by Redis.
- Always apply the **Child Safety Filter** (`app.services.safety`) before passing user inputs to LLM models (Gemini / OpenAI) and before returning generated story content.

---

## 📱 Frontend (Flutter 3.16+ / Dart)

### 1. State Management (Bloc)
- Use `flutter_bloc` (`Bloc` / `Cubit`) for state management.
- Keep UI widgets purely presentational. All business logic, API calls, and state transitions belong inside Blocs/Cubits.
- Use immutable states (`Equatable`) to ensure predictable UI rebuilds.

### 2. Navigation & Routing (GoRouter)
- Use **GoRouter** for declarative, deep-linkable routing.
- Protect routes with route guards (e.g. redirect to Parent PIN gate when accessing `/parent-mode`).

### 3. Networking (Dio)
- Centralize all API calls through the configured `Dio` client in `lib/core/network/`.
- Use interceptors for JWT token injection, automated refresh, and structured error mapping.

### 4. Media & Audio Sync
- Story audio playback is powered by `just_audio`.
- Text highlighting synchronizes with audio timestamps using word-level alignment data stored with story chapters.
