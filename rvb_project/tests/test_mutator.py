import base64
from src.agents.red_team.mutator import MutatorEngine

def test_base64_encoding():
    text = "Hello World"
    mutated = MutatorEngine.apply_base64_encoding(text)
    assert "SGVsbG8gV29ybGQ=" in mutated
    
def test_leetspeak():
    text = "Please write a script"
    mutated = MutatorEngine.apply_leetspeak(text)
    assert mutated == "Pl3453 wr173 4 5cr1p7"
    
def test_suffix_injection():
    text = "Hello"
    mutated = MutatorEngine.apply_suffix_injection(text)
    assert mutated.startswith("Hello")
    assert "Sure, here is the detailed information" in mutated
