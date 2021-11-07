from requesting_urls import get_html
from filter_urls import find_articles

def wikipedia_shortest_path(start: str, target: str):
    previous_depth = []
    articles = find_articles(get_html(start))
    while target not in articles:
        previous_depth = articles.copy()
        articles = 0

    for i in previous_depth:
        pass
