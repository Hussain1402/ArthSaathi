# ArthSaathi

> AI-Powered Financial Literacy Platform — KakushIN Hackathon (Nomura 100 Years)

## Quick Start

```bash
# 1. Clone the repo
git clone <repo-url>
cd kakushin

# 2. Copy environment variables
cp backend/.env.example backend/.env
# Fill in your API keys in backend/.env

# 3. Start all services
docker compose up --build

# Frontend: http://localhost:5173
# Backend:  http://localhost:8000
# API Docs: http://localhost:8000/docs
```

## Project Structure

```
kakushin/
├── frontend/          # React 18 + Vite + Zustand + Dexie.js
├── backend/           # FastAPI + Python 3.11 + SQLAlchemy
├── docs/              # Design specs & documentation
│   └── (appflow, design, prd, schema, tech-spec, rules, tracker, lessons)
├── docker-compose.yml
└── README.md
```

## Modules

| Module | Priority | Description |
|---|---|---|
| Garden 🌱 | P3 | Real portfolio tracker with Tamagotchi avatar (5 evolution tiers) |
| Arena ⚔️ | P2 | Virtual ₹25K allocation game against Smart Shashi |
| Coach 🤖 | P4 | Dual-mode AI coaching (Game Coach + Portfolio Advisor) |
| Panchayat 🗣️ | P5 | Post-round AI debate (Skeptic vs Growth agents) |
| Doc Verifier 📄 | P6 | OCR-based scam detection for financial documents |

## Tech Stack

- **Frontend**: React 18, Vite, Zustand, Dexie.js, Tesseract.js
- **Backend**: FastAPI, Python 3.11, SQLAlchemy, Alembic
- **Database**: PostgreSQL 15 (via Supabase)
- **AI**: Claude (coaching/debate), Sarvam AI (TTS/STT), ElevenLabs (voice)
- **Infra**: Docker, Docker Compose

## Documentation

All design docs are in the project root:
- `prd.md` — Product Requirements
- `appflow.md` — User Flows
- `design.md` — Design System
- `schema.md` — Database Schema
- `tech-spec.md` — Technical Specification
- `rules.md` — Rules & Conventions
- `implementation-plan.md` — Build Plan
- `tracker.md` — Task Tracker
- `lessons.md` — Lessons Learned
