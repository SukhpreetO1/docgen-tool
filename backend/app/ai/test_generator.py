from app.ai.client import ask_ai

def suggest_tests(code_snippet: str):
    prompt = f"""
    Generate pytest test cases for the following Python code.
    Only suggest, do not assume correctness.

    {code_snippet}
    """
    return ask_ai(prompt)
