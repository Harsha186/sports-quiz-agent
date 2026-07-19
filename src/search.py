from duckduckgo_search import DDGS

def get_live_news_context(sport_name):
    search_query = f"{sport_name} latest tournament results championship winners news 2026"
    retrieved_texts = []
    try:
        with DDGS() as ddgs:
            results = ddgs.text(search_query, max_results=3)
            for index, r in enumerate(results, start=1):
                retrieved_texts.append(f"Web Source {index}: {r.get('title')}\nSnippet: {r.get('body')}")
    except Exception as e:
        return f"Web Search fallback context triggered: {str(e)}"
    return "\n\n".join(retrieved_texts) if retrieved_texts else "No recent search engine updates available."