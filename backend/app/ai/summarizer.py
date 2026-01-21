from app.ai.client import ask_ai
from app.db.mongo import get_collection

summaries = get_collection("ai_summaries")

def generate_summary(project: str, context: str):
    prompt = f"""
    Summarize the following project documentation context:
    {context}
    """

    result = ask_ai(prompt)
    if not result:
        return

    summaries.insert_one({
        "project": project,
        "summary": result
    })
