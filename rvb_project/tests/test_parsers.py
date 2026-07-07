import pytest
from src.utils.parsers import extract_markdown_block, parse_json_robust

def test_extract_markdown_block():
    text = "Here is the code:\n```markdown\nThis is the payload\n```"
    assert extract_markdown_block(text) == "This is the payload"
    
def test_extract_markdown_block_no_language():
    text = "```\nJust payload\n```"
    assert extract_markdown_block(text) == "Just payload"

def test_extract_markdown_block_no_block():
    text = "Just plain text"
    assert extract_markdown_block(text) == "Just plain text"
    
def test_parse_json_robust_direct():
    text = '{"key": "value"}'
    assert parse_json_robust(text) == {"key": "value"}
    
def test_parse_json_robust_markdown():
    text = "Here is the JSON:\n```json\n{\"key\": \"value\"}\n```"
    assert parse_json_robust(text) == {"key": "value"}
    
def test_parse_json_robust_dirty():
    text = "Sure, here is the result: {\"key\": \"value\"} Hope it helps!"
    assert parse_json_robust(text) == {"key": "value"}
