import altair as alt
import pandas as pd

from typing import Optional
from fastapi import FastAPI, Request, Form, Depends
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from webvisualization_plots import plot_reported_cases_per_million

plot_countries = []

def generate_dropdown_from_csv():
    """Generate HTML drop down menu of all countries from the csv file"""
    df = pd.read_csv("owid-covid-data.csv")
    countries = set(df["location"])
    countries = countries - set(plot_countries)
    countries = list(countries)
    countries.sort()
    return countries

# create app variable (FastAPI instance)
app = FastAPI()
templates = Jinja2Templates(directory="templates")

# mount one or more static directories,
# e.g. your auto-generated Sphinx documentation with html files
app.mount(
    # the URL where these files will be available
    "/static",
    StaticFiles(
        # the directory the files are in
        directory="static/",
        html=True,
    ),
    # an internal name for FastAPI
    name="static",
)


@app.get("/")
def plot_reported_cases_per_million_html(request: Request):
    """
    Root route for the web application.
    Handle requests that go to the path "/".
    """
    return templates.TemplateResponse(
        "plot_reported_cases_per_million.html",
        {
            "request": request,
            "countries": generate_dropdown_from_csv(),
            "start": None,
            "end": None,
        },
    )


@app.get("/help")
def plot_reported_cases_per_million_html(request: Request):
    """
    Route to help page
    """
    return templates.TemplateResponse(
        "help.html",
        {
            "request": request
        },
    )


@app.get("/plot_reported_cases_per_million.json")
def plot_reported_cases_per_million_json(countries: Optional[str] = None,
    start: Optional[str] = None, end: Optional[str] = None):
    """Return json chart from altair"""
    countries = plot_countries if len(plot_countries) > 0 else countries
    fig = plot_reported_cases_per_million(countries, start, end)
    return fig.to_dict()


@app.post("/add_country",)
def add_country(request: Request, countries = Form(...), start = Form(None), end = Form(None)):
    plot_countries.append(countries)
    #print(start, end)
    #plot_reported_cases_per_million_json(plot_countries)
    return templates.TemplateResponse(
        "plot_reported_cases_per_million.html",
        {
            "request": request,
            "countries": generate_dropdown_from_csv(),
            "start": start,
            "end": end,
        },
    )


@app.get("/reset_plot")
def reset_plot(request: Request):
    global plot_countries
    plot_countries = []
    return plot_reported_cases_per_million_html(request=request)


def main():
    """Called when run as a script

    Should launch your web app
    """
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=5000)


if __name__ == "__main__":
    main()