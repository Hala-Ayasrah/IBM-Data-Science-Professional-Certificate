"""
IBM Data Science Professional Certificate
Course 10 - Applied Data Science Capstone
Module 3 - Build an Interactive Dashboard with Plotly Dash (SpaceX Launch Records)

Run:   python3 07_spacex_dash_app.py
Open:  http://127.0.0.1:8050/

Tasks covered (same numbering as the IBM lab):
  TASK 1 - Launch Site dropdown (ALL sites or one site)
  TASK 2 - Pie chart of successful launches, driven by the dropdown
  TASK 3 - Payload range slider (0 - 10,000 kg)
  TASK 4 - Payload vs. launch outcome scatter plot, driven by dropdown + slider
"""
from pathlib import Path

import pandas as pd
import plotly.express as px
from dash import Dash, Input, Output, dcc, html

# Data: a local copy next to this file is used if present, otherwise the IBM course URL.
DATA_URL = (
    "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/"
    "IBM-DS0321EN-SkillsNetwork/datasets/spacex_launch_dash.csv"
)
LOCAL_CSV = Path(__file__).with_name("spacex_launch_dash.csv")
spacex_df = pd.read_csv(LOCAL_CSV if LOCAL_CSV.exists() else DATA_URL)

max_payload = spacex_df["Payload Mass (kg)"].max()
min_payload = spacex_df["Payload Mass (kg)"].min()
launch_sites = sorted(spacex_df["Launch Site"].unique())

app = Dash(__name__)
app.title = "SpaceX Launch Records Dashboard"

app.layout = html.Div(
    children=[
        html.H1(
            "SpaceX Launch Records Dashboard",
            style={"textAlign": "center", "color": "#503D36", "font-size": 40},
        ),
        # TASK 1: Launch Site dropdown
        dcc.Dropdown(
            id="site-dropdown",
            options=[{"label": "All Sites", "value": "ALL"}]
            + [{"label": site, "value": site} for site in launch_sites],
            value="ALL",
            placeholder="Select a Launch Site here",
            searchable=True,
        ),
        html.Br(),
        # TASK 2: Pie chart (successful launches)
        html.Div(dcc.Graph(id="success-pie-chart")),
        html.Br(),
        html.P("Payload range (Kg):"),
        # TASK 3: Payload range slider
        dcc.RangeSlider(
            id="payload-slider",
            min=0,
            max=10000,
            step=1000,
            marks={i: str(i) for i in range(0, 10001, 2500)},
            value=[min_payload, max_payload],
        ),
        # TASK 4: Payload vs. outcome scatter chart
        html.Div(dcc.Graph(id="success-payload-scatter-chart")),
    ]
)


# TASK 2: pie chart callback
@app.callback(
    Output(component_id="success-pie-chart", component_property="figure"),
    Input(component_id="site-dropdown", component_property="value"),
)
def get_pie_chart(entered_site):
    if entered_site == "ALL":
        # Share of all successful launches (class = 1) contributed by each site
        return px.pie(
            spacex_df,
            values="class",
            names="Launch Site",
            title="Total Successful Launches by Site",
        )
    site_df = spacex_df[spacex_df["Launch Site"] == entered_site]
    outcome_counts = (
        site_df["class"]
        .map({1: "Success", 0: "Failure"})
        .value_counts()
        .rename_axis("Outcome")
        .reset_index(name="count")
    )
    return px.pie(
        outcome_counts,
        values="count",
        names="Outcome",
        color="Outcome",
        color_discrete_map={"Success": "#2ca02c", "Failure": "#d62728"},
        title=f"Success vs. Failed Launches for Site {entered_site}",
    )


# TASK 4: scatter chart callback
@app.callback(
    Output(component_id="success-payload-scatter-chart", component_property="figure"),
    [
        Input(component_id="site-dropdown", component_property="value"),
        Input(component_id="payload-slider", component_property="value"),
    ],
)
def get_scatter_chart(entered_site, payload_range):
    low, high = payload_range
    df = spacex_df[spacex_df["Payload Mass (kg)"].between(low, high)]
    if entered_site == "ALL":
        title = "Correlation between Payload and Success for All Sites"
    else:
        df = df[df["Launch Site"] == entered_site]
        title = f"Correlation between Payload and Success for Site {entered_site}"
    return px.scatter(
        df,
        x="Payload Mass (kg)",
        y="class",
        color="Booster Version Category",
        hover_data=["Launch Site", "Booster Version"],
        title=title,
    )


if __name__ == "__main__":
    app.run()
