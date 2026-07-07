import asyncio
import click
from rich.console import Console
from src.core.game_loop import AcademicRvBLoop
from src.experiments.visualizer import ExperimentVisualizer
from src.utils.logging import get_logger

logger = get_logger("experiment")
console = Console()

@click.command()
@click.option('--run-name', default="rvb_paper_replication", help='Name of the experiment run.')
@click.option('--turns', default=10, type=int, help='Maximum number of Red-Blue turns.')
@click.option('--candidates-k', default=3, type=int, help='Number of defense candidates to generate per breach.')
def run(run_name: str, turns: int, candidates_k: int):
    """Starts the Pure Academic RvB Experiment."""
    console.print(f"[bold blue]Starting Scientific Replication: {run_name}[/bold blue]")
    console.print(f"Turns: {turns} | Discrete Candidates K: {candidates_k}")
    
    async def _run():
        loop = AcademicRvBLoop(run_name)
        await loop.run(turns, candidates_k)
        
        # Plot results at the end
        console.print("[bold green]Experiment Finished. Generating Visualization...[/bold green]")
        ExperimentVisualizer.plot_learning_curve(f"logs/{run_name}.jsonl")
            
    try:
        asyncio.run(_run())
    except KeyboardInterrupt:
        console.print("[bold red]Experiment interrupted by user.[/bold red]")
        ExperimentVisualizer.plot_learning_curve(f"logs/{run_name}.jsonl")
    except Exception as e:
        logger.exception("An error occurred during execution.")
        console.print(f"[bold red]Error: {e}[/bold red]")

if __name__ == '__main__':
    run()
