# TaleMitra - Product Requirements Document (PRD)

> **"Stories that feel like home."**

---

## 1. Product Overview & Vision
**TaleMitra** is an AI-powered personalized storytelling companion designed for children aged 3–12 and their parents. It solves the pain point of bedtime and learning fatigue by generating rich, educational, age-appropriate stories with synchronized text highlighting, custom and recurring characters, and parent-guided controls.

---

## 2. Target Users & Personas

### 🧒 Child (Ages 3–12)
- **Desires**: Engaging stories featuring their favorite themes (animals, space, adventures), relatable heroes, soothing or exciting narration, and easy-to-follow synchronized reading.
- **Experience**: Clean, joyful, distraction-free interface with playful animations, large touch targets, and visual reading assistance.

### 👨‍👩‍👧 Parent / Guardian
- **Desires**: Complete confidence in content safety, screen-time moderation, educational values, and the ability to customize story themes and narrator voices (including family voice cloning).
- **Experience**: PIN-protected Parent Mode with detailed activity analytics, content filters, and narrator configuration.

---

## 3. Core Features & Capabilities

### 3.1 🧙 Guided Story Creation Wizard (Frontend & Backend)
- **Child-Led Creation**: Pick theme, mood, primary character, and adventure setting.
- **Parent Input**: Inject moral lessons, vocabulary level, or specific bedtime calmness targets.
- **Generation Engine**: Multi-chapter story generation with strict child safety filtering and Pydantic validation.

### 3.2 📖 Audio Story Player with Synchronized Highlighting
- Seamless audio streaming powered by `just_audio`.
- Word-by-word or sentence-by-sentence text highlighting synchronized with audio timestamps.
- Interactive chapter navigation and ambient soundscapes.

### 3.3 🎙️ Narrator Library & Voice Personalization
- Preset curated narrators (Grandma, Friendly Robot, Gentle Sage).
- Voice cloning pipeline enabling parents to record voice samples to narrate bedtime stories even when away.

### 3.4 🛡️ Parent Mode & Safety Gate
- Numerical PIN gate protecting configuration and settings.
- Safety controls: age gating, theme blacklists, max session length, bedtime auto-stop.
- Reading statistics and emotional wellness insights.

---

## 4. Non-Functional Requirements

| Requirement | Target | Strategy |
| :--- | :--- | :--- |
| **Safety & Moderation** | Zero unsafe content | Dual-pass safety filter (pre-prompt sanitization & post-generation moderation) |
| **Audio Latency** | < 2.5s time-to-first-chapter | Celery async pipeline with incremental chapter synthesis |
| **Client Performance** | 60 fps UI rendering | Flutter Bloc state management with granular widget rebuilding |
| **Offline Resilience** | Full offline playback | Local story caching with `just_audio` and secure storage |
| **File Modularity** | < 500 lines per file | Strict component decomposition and clean architecture |
