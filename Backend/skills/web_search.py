import re

def create_search_url(text):
    """Extracts the query from text and creates a Google search URL."""
    match = re.search(r'(search for|google|look up|find)\s+(.+)', text, re.IGNORECASE)
    
    if match:
        query = match.group(2)
        url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
        return {
            "text": f"Here is what I found for {query} on the web.",
            "action": "open_url",
            "url": url
        }
    
    return {
        "text": "I'm not sure what you want me to search for. Please try again.",
        "action": None
    }