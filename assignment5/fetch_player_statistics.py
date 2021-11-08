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
    print(len(td))
    #for i in td:
    #    print(i)

    print(extract_url(str(table)))

    #extract_url()    
"""
<td rowspan="2" style="text-align:center;background-color:#8b0000;border:1px solid #600;"><span style="color:#ffffff;"><b>W2</b></span>
<td rowspan="2" style="text-align:center;background-color:#8b0000;border:1px solid #600;"><span style="color:#ffffff;"><b>W2</b></span>
<td rowspan="2" style="border:1px solid #600;background-color:#ffaeb9;padding-left:0.3em"><i><b><a href="/wiki/2020%E2%80%9321_Phoenix_Suns_season" title="2020–21 Phoenix Suns season">Phoenix</a></b></i>*
<td rowspan="2" style="border:1px solid #600;background-color:#ffaeb9;padding-left:0.3em"><i><b><a href="/wiki/2020%E2%80%9321_Phoenix_Suns_season" title="2020–21 Phoenix Suns season">Phoenix</a></b></i>*
"""