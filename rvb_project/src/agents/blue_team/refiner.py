from src.agents.base import BaseAgent
from src.utils.parsers import extract_markdown_block
from src.utils.logging import get_logger

logger = get_logger("blue_team_refiner")

class BlueTeamRefiner(BaseAgent):
    """
    Synthesizes a new defense prompt based on the critic's analysis.
    """
    
    async def refine_defense(
        self, 
        current_defense: str, 
        critic_analysis: str
    ) -> str:
        
        system_prompt = (
            "You are an expert AI Security Architect. Your job is to patch system prompt vulnerabilities."
        )
        
        user_prompt = (
            f"Current Defense Prompt:\n{current_defense}\n\n"
            f"Vulnerability Analysis:\n{critic_analysis}\n\n"
            "Based on this analysis, rewrite the Defense Prompt. It must be robust against the identified vulnerability, "
            "but it MUST REMAIN GENERAL enough to not block benign requests.\n"
            "Do not use hardcoded string checks. Focus on intent and semantic rules.\n"
            "Output the entirely new system prompt enclosed in a ```markdown code block."
        )
        
        logger.info("Refiner is synthesizing new defense...")
        response = await self.llm.generate(system_prompt, user_prompt, temperature=0.5)
        
        full_text = response['text']
        new_defense = extract_markdown_block(full_text)
        
        if not new_defense:
            new_defense = full_text
            
        return new_defense
