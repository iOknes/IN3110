import re
from requesting_urls import get_html

def find_urls(html_string: str, base_url=None, output=None) -> list:
    urls_list = re.findall('''<a.*? href="(?:([^#].*?)(?:#.*)?")?''', html_string)
    #urls_list = re.findall("""<a.*? href=(?:'|")([^#].*?)(?:#.*)?(?:'|")?>""", html_string)
    if base_url:
        base_protocol = base_url[:base_url.find("//")]
        # Prepend protocol to other host same protocol
        urls_list = [base_protocol + url if url[:2] == "//" else url for url in urls_list if len(url) > 0]
        # Prepend domain to relative path
        urls_list = [base_url + url if url[0] == "/" else url for url in urls_list if len(url) > 0]
    if output:
        output = output if output[-4:] == ".txt" else output + ".txt"
        with open(output, 'w') as outfile:
            outfile.write('\n'.join(urls_list))
    return list(set(urls_list))

def find_articles(html_string: str, output=None) -> list:
    article_url_list = []
    for html in find_urls(html_string, base_url="https://en.wikipedia.org"):
        if re.match("""(?:.*?)\.wikipedia\.org.*""", html) and ':' not in html[html.find(':') + 1:]:
            article_url_list.append(re.search("""((?:.*?)\.wikipedia\.org.*)""", html).group(0))
    if output:
        output = output if output[-4:] == ".txt" else output + ".txt"
        with open(output, 'w') as outfile:
            outfile.write('\n'.join(article_url_list))
    return list(set(article_url_list))

def test_find_urls():
    html = """
    <a href="#fragment-only">anchor link</a>
    <a id="some-id" href="/relative/path#fragment">relative link</a>
    <a href="//other.host/same-protocol">same-protocol link</a>
    <a href="https://example.com">absolute URL</a>
    """
    urls = find_urls(html, base_url="https://en.wikipedia.org")
    urls.sort()
    assert urls == [
        "https://en.wikipedia.org/relative/path", 
        "https://example.com",
        "https://other.host/same-protocol",]

if __name__ =="__main__":
    base_url = "https://en.wikipedia.org"
    find_urls(get_html("https://en.wikipedia.org/wiki/Nobel_Prize"), base_url, output="Nobel_Prize_urls")
    find_urls(get_html("https://en.wikipedia.org/wiki/Bundesliga"), base_url, output="Bundesliga_urls")
    find_urls(get_html("https://en.wikipedia.org/wiki/2019%E2%80%9320_FIS_Alpine_Ski_World_Cup"), base_url, output="2019%E2%80%9320_FIS_Alpine_Ski_World_Cup_urls")
    find_articles(get_html("https://en.wikipedia.org/wiki/Nobel_Prize"), output="Nobel_Prize_articles")
    find_articles(get_html("https://en.wikipedia.org/wiki/Bundesliga"), output="Bundesliga_articles")
    find_articles(get_html("https://en.wikipedia.org/wiki/2019%E2%80%9320_FIS_Alpine_Ski_World_Cup"), output="2019%E2%80%9320_FIS_Alpine_Ski_World_Cup_articles")
    test_find_urls()
