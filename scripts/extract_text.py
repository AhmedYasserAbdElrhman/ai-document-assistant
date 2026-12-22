import requests
from bs4 import BeautifulSoup

def extract_text(url: str, text_limit: int) -> str:
    request = requests.get(url=url)
    parsed_paged = BeautifulSoup(request.text, "html.parser")
    clean_text = parsed_paged.get_text("\n", strip=True)
    if len(clean_text) > text_limit:
        print(len(clean_text))
        raise SystemExit("Page is too long")
    return clean_text
