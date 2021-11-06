from bs4 import BeautifulSoup
import requests as req

def extract_events(url: str) -> list:
    disciplines = {
        "DH": "Downhill",
        "SL": "Slalom",
        "GS": "Giant Slalom",
        "SG": "Super Giant Slalom", "AC": "Alpine Combined",
        "PG": "Parallel Giant Slalom",}
    
    request = req.get(url)
    soup = BeautifulSoup(request.text, "html.parser")
    # Find title with id Calendar_2, which is a child of the h3 that is a sibling of the table we want
    cal_table = soup.find("span", {"id":"Calendar_2"}).parent.find_next_sibling(name="table")
    cal_rows = cal_table.find_all("tr")

    events = []
    venue = ""
    rows = cal_rows[1:]

    for row in rows:
        items = [i.get_text().strip() for i in row.find_all("td", {"align":"right"})]
        if len(items) > 1:
            date = items[0]
            # If the two right aligned items are not neighbors, store the item between them as the venue
            if (right_aligneds := row.find_all("td", {"align":"right"}))[0].find_next_sibling("td") != right_aligneds[1]:
                venue = row.find("span", {"class":"flagicon"}).find_next_sibling().get_text()
            disciplin = disciplines[items[1][:2]] + ", " + items[1][3:]
            events.append((date, venue, disciplin))

    return events

if __name__ == "__main__":
    url = "https://en.wikipedia.org/wiki/2020%E2%80%9321_FIS_Alpine_Ski_World_Cup"
    events = extract_events(url)
    print(events)
