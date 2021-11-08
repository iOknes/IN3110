import re

from bs4 import BeautifulSoup
from requesting_urls import get_html

def extract_url(html: str) -> list:
    soup = BeautifulSoup(html, "html.parser")
    cells = soup.find_all("a")
    teams = list(set([cell["href"] for cell in cells if cell["href"][:21] == "/wiki/2020%E2%80%9321"]))
    teams = ["https://en.wikipedia.org" + team if team[0] == '/' else team for team in teams]
    """"
    This section is here if you'd rather have the main article about the team,
    not the specific season
    teams = [BeautifulSoup(get_html(team), "html.parser") for team in teams]
    teams = [team.find("span", {"class":"fn org"}).a["href"] for team in teams]
    teams = ["https://en.wikipedia.org" + team if team[0] == '/' else team for team in teams]
    """
    return teams

if __name__ == "__main__":
    url = "https://en.wikipedia.org/wiki/2021_NBA_playoffs"
    html = get_html(url)
    soup = BeautifulSoup(html, "html.parser")
    table = soup.find("span", {"id":"Bracket"}).parent.find_next_sibling("table")
    
    cells = table.find_all("td")

    """
    The conference semifinalists are all teams that have at some point won a 
    round. Thus, by filter away all teams that never appear in bold, we get the 
    conference semifinalists. This approach could work for getting the  
    finalists too, but then requiering a ceratin number of occurences.
    """
    semi_finalists = [cell for cell in cells if cell.b]
    semi_finalists = list(set([cell.a["href"] for cell in semi_finalists if cell.a and cell.a["href"][:10] == "/wiki/2020"]))

    print(extract_url(str(table)))
