from os import stat
import re

from bs4 import BeautifulSoup
from requesting_urls import get_html

def extract_url(html: str) -> list:
    soup = BeautifulSoup(html, "html.parser")
    cells = soup.find_all("a")
    teams = list(set([cell["href"] for cell in cells if cell["href"][:21] == "/wiki/2020%E2%80%9321"]))
    teams = ["https://en.wikipedia.org" + team if team[0] == '/' else team for team in teams]
    # Sort list to create consistant output
    teams.sort()
    """"
    This section is here if you'd rather have the main article about the team,
    not the specific season
    teams = [BeautifulSoup(get_html(team), "html.parser") for team in teams]
    teams = [team.find("span", {"class":"fn org"}).a["href"] for team in teams]
    teams = ["https://en.wikipedia.org" + team if team[0] == '/' else team for team in teams]
    """
    return teams

def extract_player(url):
    base_url = "https://en.wikipedia.org"
    html = get_html(url)
    soup = BeautifulSoup(html, "html.parser")
    roster = soup.find("span", {"id":"Roster"})
    roster = roster.parent.find_next_sibling("table").tbody.table
    # From index 1 to remove header. Wouldn't allow to search only <tbody>
    players = roster.find_all("tr")[1:]
    # Get the links from the column of names
    players = [player.find_all("td")[2].a for player in players]
    # Make a list of tuples with (name, url)
    players = [(player.text, base_url + player["href"]) for player in players]
    return players

def extract_player_statistics(player_url):
    html = get_html(player_url)
    soup = BeautifulSoup(html, "html.parser")
    regular_season = soup.find("span", {"id":"Regular_season"}).parent
    table = regular_season.find_next_sibling("table").tbody.find_all("tr")
    season = [i for i in table if len(i.find_all("td")) > 0 and i.find_all("td")[0].text.strip() == "2020–21"][0]
    header = table[0].find_all("th")
    season_21 = season.find_all("td")
    dict = {}
    for i, j in zip(header, season_21):
        if i.text.strip() not in ["Year", "Team"]:
            dict[i.text.strip()] = float(j.text.strip())
        else:
            dict[i.text.strip()] = j.text.strip()
    #print(header)
    #print(len(header), len(season_21))
    
    return dict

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

    table_html = str(table)
    teams = extract_url(table_html)
    players = extract_player(teams[0])
    statistics = extract_player_statistics(players[0][1])
    print(statistics)
