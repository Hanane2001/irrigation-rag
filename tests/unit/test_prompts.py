from app.modules.rag.prompts import RAG_PROMPT, SYSTEM_INSTRUCTION

def test_system_instruction_contains_grounding_rules():
    assert "only the information provided in the context" in SYSTEM_INSTRUCTION
    assert "Do not invent facts" in SYSTEM_INSTRUCTION

def test_system_instruction_requires_same_language():
    assert "same language as the user's question" in SYSTEM_INSTRUCTION

def test_rag_prompt_has_required_variables():
    assert set(RAG_PROMPT.input_variables) == {
        "instruction",
        "context",
        "question",
    }

def test_rag_prompt_formats_successfully():
    result = RAG_PROMPT.format(instruction=SYSTEM_INSTRUCTION, context="Irrigation water management information.", question="How can farmers manage water?",)
    assert "Irrigation water management information." in result
    assert "How can farmers manage water?" in result