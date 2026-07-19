import json
from openai import OpenAI
from src.config import OPENAI_API_KEY
from src.database import query_historic_facts
from src.search import get_live_news_context

def compile_quiz_data(sport, difficulty):
    db_matches = query_historic_facts(sport=sport, query_text=f"{sport} history cup championships records", n_results=2)
    db_context = "\n".join(db_matches) if db_matches else "No offline historic data recorded."
    web_context = get_live_news_context(sport)
    unified_context = f"=== HISTORICAL FACTS ===\n{db_context}\n\n=== LIVE INTERNET NEWS ===\n{web_context}"

    client = OpenAI(api_key=OPENAI_API_KEY)
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": f"You are an expert quiz creator. Write multiple-choice quizzes relying strictly on the provided Context. Do not hallucinate outside this text:\n\n{unified_context}"},
            {"role": "user", "content": f"Generate exactly 4 unique MCQs for the sport: {sport}. Difficulty: {difficulty}. Return ONLY a JSON object containing a 'questions' array with keys: 'question', 'options' (containing unique keys A, B, C, D), 'correct_answer' (single letter), and 'explanation'."}
        ],
        response_format={"type": "json_object"},
        temperature=0.3
    )
    parsed_json = json.loads(response.choices[0].message.content)
    return parsed_json.get("questions", parsed_json), unified_context