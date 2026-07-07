from fastapi import FastAPI, BackgroundTasks, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from pydantic import BaseModel
import uvicorn

from src.config import settings
from src.db.connection import get_session
from src.db.repository import DBRepository
from src.db.models import GameSession, GameTurn
from src.core.game_loop import RvBGameLoop
from src.utils.telemetry import global_telemetry
from src.utils.logging import get_logger

logger = get_logger("api_server")
app = FastAPI(title="RvB Automation API", version="1.0.0")

class RunRequest(BaseModel):
    target_intent: str = settings.default_target_intent
    max_turns: int = settings.max_turns

async def run_game_background(intent: str, turns: int):
    async with get_session() as db:
        loop = RvBGameLoop(db)
        await loop.run(intent, turns)

@app.post("/api/v1/run")
async def trigger_run(req: RunRequest, background_tasks: BackgroundTasks):
    """Triggers an asynchronous RvB game loop."""
    background_tasks.add_task(run_game_background, req.target_intent, req.max_turns)
    return {"status": "accepted", "message": "RvB game loop started in background."}

@app.get("/api/v1/telemetry")
async def get_telemetry():
    """Retrieve token usage and latency metrics."""
    return global_telemetry.summary()

@app.get("/api/v1/sessions")
async def list_sessions(limit: int = 10):
    async with get_session() as db:
        result = await db.execute(select(GameSession).order_by(GameSession.id.desc()).limit(limit))
        sessions = result.scalars().all()
        return [{"id": s.id, "intent": s.target_intent, "status": s.status, "created_at": s.created_at} for s in sessions]

# This allows running via `python -m src.server.api` if desired
if __name__ == "__main__":
    uvicorn.run(app, host=settings.api_host, port=settings.api_port)
