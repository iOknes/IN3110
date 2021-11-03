import requests as req

def get_html(url, params=None, output=None):
    response = req.get(url, params=params)
    html_str = response.text
    if output:
        output = output if output[-4:] == ".txt" else output + ".txt"
        with open(output, 'w') as outfile:
            outfile.write(html_str)
    return html_str

if __name__ == "__main__":
    get_html("https://en.wikipedia.org/wiki/Studio_Ghibli", output="Studio_Ghibli")
    get_html("https://en.wikipedia.org/wiki/Star_Wars", output="Star_Wars.txt")
    get_html("https://en.wikipedia.org/w/index.php", params={"title": "Main_Page", "action": "info"}, output="main_page")
