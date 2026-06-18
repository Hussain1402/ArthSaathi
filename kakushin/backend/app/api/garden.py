"""Garden API — real portfolio tracking + Tamagotchi avatar."""


from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.core.database import get_db
from app.models.garden_state import GardenState
from app.models.garden_portfolio import GardenPortfolio
from app.schemas.garden import HoldingCreate, HoldingUpdate

router = APIRouter()


def _compute_portfolio_score(holdings: list[GardenPortfolio]) -> dict:
    """Compute portfolio score from holdings.

    Formula:
        score = diversification(30) + idle_cash_penalty(25) + goal_alignment(25) + consistency(20)
    Returns dict with score, tier, state, and metrics.
    """
    if not holdings:
        return {
            "portfolio_score": 50,
            "avatar_tier": 3,
            "avatar_state": "stable",
            "diversification_ratio": 0.0,
            "idle_cash_pct": 100.0,
            "total_invested": 0.0,
            "total_current_value": 0.0,
        }

    active = [h for h in holdings if h.is_active]
    if not active:
        return {
            "portfolio_score": 50,
            "avatar_tier": 3,
            "avatar_state": "stable",
            "diversification_ratio": 0.0,
            "idle_cash_pct": 100.0,
            "total_invested": 0.0,
            "total_current_value": 0.0,
        }

    total_invested = sum(h.amount_invested for h in active)
    total_current_value = sum(h.current_value for h in active)
    categories = set(h.category for h in active)
    num_categories = len(categories)

    # Diversification score (0-30): more categories = better
    max_categories = 10
    diversification_ratio = min(num_categories / max_categories, 1.0)
    diversification_score = diversification_ratio * 30

    # Idle cash penalty (0-25): lower idle = better
    # If total_invested > 0, idle_cash is low → score is high
    idle_cash_pct = max(0, 100 - min((total_invested / max(total_current_value, 1)) * 100, 100))
    idle_cash_score = (1 - idle_cash_pct / 100) * 25

    # Performance score (0-25): profit ratio
    if total_invested > 0:
        profit_ratio = (total_current_value - total_invested) / total_invested
        performance_score = max(0, min((profit_ratio + 0.5) / 1.0, 1.0)) * 25
    else:
        performance_score = 12.5

    # Consistency score (0-20): number of holdings as proxy
    consistency_score = min(len(active) / 5, 1.0) * 20

    score = int(diversification_score + idle_cash_score + performance_score + consistency_score)
    score = max(0, min(score, 100))

    # Derive tier and state
    if score >= 81:
        tier, state = 5, "thriving"
    elif score >= 61:
        tier, state = 4, "growing"
    elif score >= 41:
        tier, state = 3, "stable"
    elif score >= 21:
        tier, state = 2, "struggling"
    else:
        tier, state = 1, "critical"

    return {
        "portfolio_score": score,
        "avatar_tier": tier,
        "avatar_state": state,
        "diversification_ratio": round(diversification_ratio, 2),
        "idle_cash_pct": round(idle_cash_pct, 1),
        "total_invested": round(total_invested, 2),
        "total_current_value": round(total_current_value, 2),
    }


@router.get("/garden/{user_id}")
async def get_garden_state(
    user_id: str,
    db: AsyncSession = Depends(get_db),
):
    """Fetch garden state + holdings + avatar tier. Always fresh from DB, never cached."""
    # Get garden state
    result = await db.execute(
        select(GardenState).where(GardenState.user_id == user_id)
    )
    garden = result.scalar_one_or_none()
    if not garden:
        raise HTTPException(status_code=404, detail="Garden state not found")

    # Get holdings
    holdings_result = await db.execute(
        select(GardenPortfolio)
        .where(GardenPortfolio.user_id == user_id)
        .where(GardenPortfolio.is_active == True)
        .order_by(GardenPortfolio.created_at.desc())
    )
    holdings = holdings_result.scalars().all()

    return {
        "data": {
            "avatar_tier": garden.avatar_tier,
            "avatar_state": garden.avatar_state,
            "portfolio_score": garden.portfolio_score,
            "diversification_ratio": garden.diversification_ratio,
            "idle_cash_pct": garden.idle_cash_pct,
            "total_invested": garden.total_invested,
            "total_current_value": garden.total_current_value,
            "streak_days": garden.streak_days,
            "holdings": [
                {
                    "id": str(h.id),
                    "asset_name": h.asset_name,
                    "category": h.category,
                    "amount_invested": h.amount_invested,
                    "current_value": h.current_value,
                    "profit_loss": round(h.current_value - h.amount_invested, 2),
                    "profit_loss_pct": round(
                        ((h.current_value - h.amount_invested) / h.amount_invested * 100)
                        if h.amount_invested > 0 else 0, 1
                    ),
                    "date_added": str(h.date_added),
                    "notes": h.notes,
                }
                for h in holdings
            ],
            "holdings_count": len(holdings),
        }
    }


@router.post("/garden/holding")
async def add_holding(
    payload: HoldingCreate,
    db: AsyncSession = Depends(get_db),
):
    """Add a portfolio holding. Recalculates portfolio score and avatar tier."""
    holding = GardenPortfolio(
        user_id=payload.user_id,
        asset_name=payload.asset_name,
        category=payload.category,
        amount_invested=payload.amount_invested,
        current_value=payload.current_value,
        notes=payload.notes,
    )
    db.add(holding)
    await db.flush()

    # Recalculate portfolio score
    holdings_result = await db.execute(
        select(GardenPortfolio)
        .where(GardenPortfolio.user_id == payload.user_id)
        .where(GardenPortfolio.is_active == True)
    )
    all_holdings = holdings_result.scalars().all()
    metrics = _compute_portfolio_score(all_holdings)

    # Update garden state
    garden_result = await db.execute(
        select(GardenState).where(GardenState.user_id == payload.user_id)
    )
    garden = garden_result.scalar_one_or_none()
    if garden:
        garden.portfolio_score = metrics["portfolio_score"]
        garden.avatar_tier = metrics["avatar_tier"]
        garden.avatar_state = metrics["avatar_state"]
        garden.diversification_ratio = metrics["diversification_ratio"]
        garden.idle_cash_pct = metrics["idle_cash_pct"]
        garden.total_invested = metrics["total_invested"]
        garden.total_current_value = metrics["total_current_value"]

    return {
        "data": {
            "holding_id": str(holding.id),
            "new_portfolio_score": metrics["portfolio_score"],
            "new_avatar_tier": metrics["avatar_tier"],
            "new_avatar_state": metrics["avatar_state"],
        }
    }


@router.put("/garden/holding/{holding_id}")
async def update_holding(
    holding_id: str,
    payload: HoldingUpdate,
    db: AsyncSession = Depends(get_db),
):
    """Update a portfolio holding's current value or details."""
    result = await db.execute(
        select(GardenPortfolio).where(GardenPortfolio.id == holding_id)
    )
    holding = result.scalar_one_or_none()
    if not holding:
        raise HTTPException(status_code=404, detail="Holding not found")

    if payload.asset_name is not None:
        holding.asset_name = payload.asset_name
    if payload.category is not None:
        holding.category = payload.category
    if payload.current_value is not None:
        holding.current_value = payload.current_value
    if payload.amount_invested is not None:
        holding.amount_invested = payload.amount_invested
    if payload.notes is not None:
        holding.notes = payload.notes

    await db.flush()

    # Recalculate
    holdings_result = await db.execute(
        select(GardenPortfolio)
        .where(GardenPortfolio.user_id == holding.user_id)
        .where(GardenPortfolio.is_active == True)
    )
    all_holdings = holdings_result.scalars().all()
    metrics = _compute_portfolio_score(all_holdings)

    garden_result = await db.execute(
        select(GardenState).where(GardenState.user_id == holding.user_id)
    )
    garden = garden_result.scalar_one_or_none()
    if garden:
        garden.portfolio_score = metrics["portfolio_score"]
        garden.avatar_tier = metrics["avatar_tier"]
        garden.avatar_state = metrics["avatar_state"]
        garden.diversification_ratio = metrics["diversification_ratio"]
        garden.idle_cash_pct = metrics["idle_cash_pct"]
        garden.total_invested = metrics["total_invested"]
        garden.total_current_value = metrics["total_current_value"]

    return {"data": {"updated": True, **metrics}}


@router.delete("/garden/holding/{holding_id}")
async def delete_holding(
    holding_id: str,
    db: AsyncSession = Depends(get_db),
):
    """Soft-delete a holding (mark as inactive). Recalculates score."""
    result = await db.execute(
        select(GardenPortfolio).where(GardenPortfolio.id == holding_id)
    )
    holding = result.scalar_one_or_none()
    if not holding:
        raise HTTPException(status_code=404, detail="Holding not found")

    holding.is_active = False
    await db.flush()

    # Recalculate
    holdings_result = await db.execute(
        select(GardenPortfolio)
        .where(GardenPortfolio.user_id == holding.user_id)
        .where(GardenPortfolio.is_active == True)
    )
    all_holdings = holdings_result.scalars().all()
    metrics = _compute_portfolio_score(all_holdings)

    garden_result = await db.execute(
        select(GardenState).where(GardenState.user_id == holding.user_id)
    )
    garden = garden_result.scalar_one_or_none()
    if garden:
        garden.portfolio_score = metrics["portfolio_score"]
        garden.avatar_tier = metrics["avatar_tier"]
        garden.avatar_state = metrics["avatar_state"]
        garden.diversification_ratio = metrics["diversification_ratio"]
        garden.idle_cash_pct = metrics["idle_cash_pct"]
        garden.total_invested = metrics["total_invested"]
        garden.total_current_value = metrics["total_current_value"]

    return {"data": {"deleted": True, **metrics}}
