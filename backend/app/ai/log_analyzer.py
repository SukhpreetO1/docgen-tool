from app.ai.client import ask_ai

def analyze_logs(logs: list):
    prompt = f"""
    Analyze these logs and identify patterns, errors, and possible causes:
    {logs}
    """
    return ask_ai(prompt)
