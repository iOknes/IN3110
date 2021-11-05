import re
from requesting_urls import get_html

from filter_urls import find_urls

jan = r"\b[jJ]an(?:uary)?\b"
feb = r"\b[fF]eb(?:ruary)?\b"
mar = r"\b[mM]ar(?:ch)?\b"
apr = r"\b[aA]pr(?:il)?\b"
may = r"\b[mM]ay\b"
jun = r"\b[jJ]une?\b"
jul = r"\b[jJ]uly?\b"
aug = r"\b[aA]ug(?:ust)?\b"
sep = r"\b[sS]ept?(?:ember)?\b"
oct = r"\b[oO]ct(?:ober)?\b"
nov = r"\b[nN]ov(?:ember)?\b"
dec = r"\b[dD]ec(?:ember)?\b"
month = rf"(?:{jan}|{feb}|{mar}|{apr}|{may}|{jun}|{jul}|{aug}|{sep}|{oct}|{nov}|{dec})"
iso_month_format = r"\b(?:0\d|1[0-2])\b"

day = r"\b(?:[0-2]\d|3[0-1])\b"

year = r"\d{4}"

dmy = rf"{day}\s{month}\s{year}"
mdy = rf"{month}\s{day}\s{year}"
ymd = rf"{year}\s{month}\s{day}"
iso = rf"{year}-{iso_month_format}-{day}"

def find_dates(html_string , output=None):
    """
    Finds all dates in a html string.
    The returned list is in the following format:
    - 1998/10/12 - 1998/11/04
    - 1999/01/13
    The following formats are considered when searching: DMY: 13 Oct(ober) 2020
    MDY: Oct(ober) 13, 2020 YMD: 2020 Oct(ober) 13
    ISO: 2020-10-13
    # Finish Docstrng Here
    Returns:
    results (list): A list with all the dates found in Y/M/D format
    """

    "DMY: 13 Oct(ober) 2020"
    """"""
    "MDY: Oct(ober) 13, 2020"
    """"""
    "YMD: 2020 Oct(ober) 13"
    """"""
    "ISO: 2020-10-13"
    """"""
    
    results = []
    results += [re.sub(rf"({day})\s({month})\s({year})", r"\3/\2/\1 ", i) for i in re.findall(dmy, html_string)]
    results += [re.sub(rf"({month})\s({day})\s({year})", r"\3/\1/\2 ", i) for i in re.findall(mdy, html_string)]
    results += [re.sub(rf"({year})\s({month})\s({day})", r"\1/\2/\3 ", i) for i in re.findall(ymd, html_string)]
    results += [re.sub(rf"({year})-({iso_month_format})-({day})", r"\1/\2/\3 ", i) for i in re.findall(iso, html_string)]

    month_lookup = {"jan": "01", "feb": "02", "mar": "03", "apr": "04",
                    "may": "05", "jun": "06", "jul": "07", "aug": "08",
                    "sep": "09", "oct": "10", "nov": "11", "dec": "12",}
    
    for key in month_lookup:
        """
        Replace text between first and second '/' with the appropriate number 
        string from the month_lookup dict if the dates start matches the key.

        Everything before the if is assembling the new string
        The fixed index 5 is here because all dates will start with "YYYY/"
        """
        results = [i[:5] + month_lookup[key] + i[5+i[5:].find('/'):] if i.lower().startswith(key, 5) else i for i in results]

    results.sort()

    if output:
        output = output if output[-4:] == ".txt" else output + ".txt"
        with open(output, 'w') as outfile:
            outfile.write('\n'.join(results))

    return results

if __name__ == "__main__":
    html = get_html("https://en.wikipedia.org/wiki/J._K._Rowling")
    find_dates(html, output="jkrowling")
    html = get_html("https://en.wikipedia.org/wiki/Richard_Feynman")
    find_dates(html, output="richardfeynman")
    html = get_html("https://en.wikipedia.org/wiki/Hans_Rosling")
    find_dates(html, output="hansrosling")
