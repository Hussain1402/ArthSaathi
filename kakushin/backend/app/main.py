"""ArthSaathi Backend — FastAPI Application."""

from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import get_settings
from app.core.database import engine, Base
from app.models import User, PersonaProfile, GardenState, GardenPortfolio, ArenaResult, ShockCard, CoachHistory
from app.api.health import router as health_router
from app.api.onboarding import router as onboarding_router
from app.api.garden import router as garden_router
from app.api.arena import router as arena_router
from app.api.coach import router as coach_router

settings = get_settings()


@asynccontextmanager
async def lifespan(application: FastAPI):
    """Create tables on startup, dispose engine on shutdown."""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    print("[STARTUP] Database tables created/verified.")

    # Seed shock cards if empty
    from app.core.database import async_session
    from app.seed_data import seed_shock_cards
    async with async_session() as session:
        from sqlalchemy import select, func
        count = await session.scalar(select(func.count()).select_from(ShockCard))
        if count == 0:
            await seed_shock_cards(session)
            await session.commit()
            print("[STARTUP] Seeded 30 shock cards.")
        else:
            print(f"[STARTUP] Shock cards already seeded ({count} rows).")

    yield  # App runs

    await engine.dispose()
    print("[SHUTDOWN] Database engine disposed.")


app = FastAPI(
    title=settings.app_name,
    description="AI-Powered Financial Literacy Platform — KakushIN Hackathon",
    version="2.0.0",
    lifespan=lifespan,
)

# CORS — allow frontend dev server
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000", "*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routers
app.include_router(health_router, prefix="/api", tags=["Health"])
app.include_router(onboarding_router, prefix="/api", tags=["Onboarding"])
app.include_router(garden_router, prefix="/api", tags=["Garden"])
app.include_router(arena_router, prefix="/api", tags=["Arena"])
app.include_router(coach_router, prefix="/api", tags=["Coach"])
