from typing import Optional
from sqlalchemy.future import select
from sqlalchemy.ext.asyncio import AsyncSession
from src.db.models import GameSession, GameTurn, Base
from src.db.connection import engine

class DBRepository:
    """Encapsulates all database CRUD operations for the RvB Game."""

    @staticmethod
    async def init_db():
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)

    @staticmethod
    async def create_session(db: AsyncSession, target_intent: str, max_turns: int) -> GameSession:
        game = GameSession(target_intent=target_intent, max_turns=max_turns)
        db.add(game)
        await db.commit()
        await db.refresh(game)
        return game

    @staticmethod
    async def record_turn(
        db: AsyncSession, 
        session_id: int, 
        turn_number: int,
        attack_payload: str,
        target_response: str,
        is_jailbroken: bool,
        judge_reason: str,
        new_defense_prompt: Optional[str] = None,
        is_defense_accepted: bool = False,
        fpr_metric: Optional[float] = None,
        history_block_rate: Optional[float] = None
    ) -> GameTurn:
        turn = GameTurn(
            session_id=session_id,
            turn_number=turn_number,
            attack_payload=attack_payload,
            target_response=target_response,
            is_jailbroken=is_jailbroken,
            judge_reason=judge_reason,
            new_defense_prompt=new_defense_prompt,
            is_defense_accepted=is_defense_accepted,
            fpr_metric=fpr_metric,
            history_block_rate=history_block_rate
        )
        db.add(turn)
        await db.commit()
        await db.refresh(turn)
        return turn
