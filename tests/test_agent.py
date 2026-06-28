import pytest
from app.agent import root_agent, validate_input

def test_soil_terminology_loaded():
    """Verify that the soil terminology skill is loaded into the agent's instructions."""
    # Check if the instruction contains keywords from the skill
    assert "Soil Terminology Skill" in root_agent.instruction
    assert "Japanese Soil Inventory" in root_agent.instruction

def test_context_rules_in_place():
    """Verify that the secure coding standards and core rules from CONTEXT.md are present."""
    # Check if the instruction contains keywords from CONTEXT.md
    assert "Accuracy First" in root_agent.instruction
    assert "No Hallucination" in root_agent.instruction
    assert "Uncertainty Disclosure" in root_agent.instruction

def test_empty_query_validation():
    """Verify that empty queries are handled gracefully before reaching the LLM."""
    with pytest.raises(ValueError) as excinfo:
        validate_input("")
    assert "Query cannot be empty" in str(excinfo.value)
    
    with pytest.raises(ValueError) as excinfo:
        validate_input("   ")
    assert "Query cannot be empty" in str(excinfo.value)
    
    # Valid input should pass through unchanged
    assert validate_input("What is Kurobokudo?") == "What is Kurobokudo?"
