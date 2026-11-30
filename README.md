# IBM Data Science Professional Certificate

This repository contains my coursework for the [IBM Data Science Professional Certificate](https://www.coursera.org/professional-certificates/ibm-data-science) on Coursera: hands-on labs, graded assignments and final projects. Each folder starts with the number of the course in the certificate, so every file can be traced back to the course and module it belongs to.

Courses 1, 3, 4, 6, 11 and 12 are not included because they did not have projects.

## Contents

### Course 2: Essential Tools for Data Scientists: Git, Jupyter & More

| File | Description |
|---|---|
| `DataScienceEcosystem.ipynb` | Final assignment. A Jupyter notebook that summarizes data science languages, libraries and tools, with simple Python examples. |

### Course 5: Python Project for Data Science

| File | Description |
|---|---|
| `Final_Project_Extracting_and_Visualizing_Stock_Data_Tesla_GameStop.ipynb` | Final project. Extracts stock prices with yfinance and quarterly revenue by web scraping (BeautifulSoup), then plots both for Tesla and GameStop. |
| `Practice_Notes_Web_Scraping_and_yfinance.ipynb` | Practice notes on requests, BeautifulSoup, Scrapy, Selenium and yfinance. |

### Course 7: Data Analysis with Python

| File | Description |
|---|---|
| `Final_Project_House_Sales_in_King_County_USA.ipynb` | Final project. Data wrangling, exploratory analysis and regression models (linear, polynomial and ridge) to predict house prices. |

### Course 8: Data Visualization with Python

| File | Description |
|---|---|
| `Final_Assignment_Part1_Automobile_Sales_Matplotlib_Seaborn_Folium.ipynb` | Final assignment, part 1. Analyzes automobile sales during recession periods with Matplotlib, Seaborn and a Folium map. |
| `Final_Assignment_Part2_Automobile_Sales_Dashboard_Plotly_Dash.py` | Final assignment, part 2. Interactive Plotly Dash dashboard with yearly and recession reports. |
| `us-states.json` | GeoJSON of US state borders used by the Folium map in part 1. |

### Course 9: Machine Learning with Python

| File | Description |
|---|---|
| `Final_Project_Rainfall_Prediction_Classifier_weatherAUS.ipynb` | Final project. Predicts rainfall from Australian weather data using scikit-learn pipelines, Random Forest and Logistic Regression tuned with GridSearchCV. |

### Course 10: Applied Data Science Capstone

The capstone predicts whether the SpaceX Falcon 9 first stage will land successfully, which drives the cost of a launch. The files follow the order of the course modules.

| Module | File | Description |
|---|---|---|
| 1. Data collection and wrangling | `01_Data_Collection_SpaceX_API.ipynb` | Collects launch data from the SpaceX REST API. |
| | `02_Data_Collection_Web_Scraping_Wikipedia.ipynb` | Scrapes Falcon 9 launch records from Wikipedia. |
| | `03_Data_Wrangling.ipynb` | Cleans the data and creates the landing outcome label. |
| 2. Exploratory data analysis | `04_EDA_with_SQL.ipynb` | Explores the launch data with SQL queries on SQLite (`my_data1.db`). |
| | `05_EDA_with_Data_Visualization.ipynb` | Explores the data with charts and prepares the model features. |
| 3. Interactive visual analytics | `06_Interactive_Visual_Analytics_with_Folium.ipynb` | Maps launch sites, launch outcomes and distances to nearby places. |
| | `07_spacex_dash_app.py` | Plotly Dash dashboard of launch success by site and payload range. |
| 4. Predictive analysis | `08_Machine_Learning_Prediction.ipynb` | Trains and compares Logistic Regression, SVM, Decision Tree and KNN. |

Main results: 66.7% of the 90 Falcon 9 launches in the dataset landed successfully. The Decision Tree had the best cross-validation accuracy (88.9%), and all four models reached 83.3% accuracy on the test set.

## Tools and libraries

Python, Jupyter, pandas, NumPy, Matplotlib, Seaborn, Folium, Plotly, Dash, scikit-learn, BeautifulSoup, requests, yfinance and SQLite.

## How to run

Install the libraries:

```bash
pip install jupyter pandas numpy matplotlib seaborn folium plotly dash scikit-learn beautifulsoup4 requests yfinance ipython-sql
```

Open any notebook with Jupyter. To start a dashboard, run its file and open http://127.0.0.1:8050/ in a browser (run one dashboard at a time, since both use port 8050):

```bash
python 10_Applied_Data_Science_Capstone/Module3_Interactive_Visual_Analytics_and_Dashboard/07_spacex_dash_app.py
```

## Notes

- The notebooks download their datasets from the IBM Skills Network links used in the course, so an internet connection is required.
- The SpaceX API used in `01_Data_Collection_SpaceX_API.ipynb` was unavailable when this repository was published, so that notebook is shown without outputs.
