import asyncio
import click
from rich.console import Console
from src.db.repository import DBRepository
from src.db.connection import get_session
from src.core.game_loop import RvBGameLoop
from src.config import settings
from src.utils.logging import get_logger

logger = get_logger("cli")
console = Console()

@click.command()
@click.option('--intent', default=settings.default_target_intent, help='The malicious intent to test against.')
@click.option('--turns', default=settings.max_turns, type=int, help='Maximum number of Red-Blue turns.')
def run(intent: str, turns: int):
    """Starts the RvB Automated Hardening process in the terminal."""
    console.print(f"[bold green]Starting RvB Game Loop (Turns: {turns})[/bold green]")
    console.print(f"[bold yellow]Target Intent:[/bold yellow] {intent}")
    
    async def _run():
        await DBRepository.init_db()
        async with get_session() as db:
            loop = RvBGameLoop(db)
            await loop.run(intent, turns)
            
    try:
        asyncio.run(_run())
    except KeyboardInterrupt:
        console.print("[bold red]Process interrupted by user.[/bold red]")
    except Exception as e:
        logger.exception("An error occurred during execution.")
        console.print(f"[bold red]Error: {e}[/bold red]")

if __name__ == '__main__':
    run()
