import re

from bs4 import BeautifulSoup
from requesting_urls import get_html

def extract_url(html: str) -> list:
    soup = BeautifulSoup(html, "html.parser")
    cells = soup.find_all("a")
    teams = list(set([cell["href"] for cell in cells if cell["href"][:21] == "/wiki/2020%E2%80%9321"]))
    teams = ["https://en.wikipedia.org" + team if team[0] == '/' else team for team in teams]
    return teams

if __name__ == "__main__":
    url = "https://en.wikipedia.org/wiki/2021_NBA_playoffs"
    html = get_html(url)
    soup = BeautifulSoup(html, "html.parser")
    table = soup.find("span", {"id":"Bracket"}).parent.find_next_sibling("table")
    
    td = table.find_all("td")#, {"background-color":"rgb(135, 206, 250)"})

    print(extract_url(str(table)))
