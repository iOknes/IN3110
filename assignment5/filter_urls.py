import re
from requesting_urls import get_html

def find_urls(html_str: str, base_url=None) -> list:
    urls_list = re.findall("""<a.*? href=(?:'|")([^#].*?)(?:#.*)?(?:'|")>""", html_str)
    if base_url:
        base_protocol = base_url[:base_url.find("//")]
        # Prepend protocol to other host same protocol
        urls_list = [base_protocol + url if url[:2] == "//" else url for url in urls_list]
        # Prepend domain to relative path
        urls_list = [base_url + url if url[0] == "/" else url for url in urls_list]
    return urls_list

def find_articles(html_str: str) -> list:
    pass

def test_find_urls():
    html = """
    <a href="#fragment-only">anchor link</a>
    <a id="some-id" href="/relative/path#fragment">relative link</a>
    <a href="//other.host/same-protocol">same-protocol link</a>
    <a href="https://example.com">absolute URL</a>
    """
    urls = find_urls(html, base_url="https://en.wikipedia.org") 
    assert urls == [
        "https://en.wikipedia.org/relative/path", 
        "https://other.host/same-protocol",
        "https://example.com", ]

if __name__ =="__main__":
    test_find_urls()
