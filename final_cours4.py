import yfinance as yf
import pandas as pd
import requests
from bs4 import BeautifulSoup
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from IPython.display import display, HTML
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)



def make_graph(stock_data, revenue_data, stock):
    fig = make_subplots(
        rows=2, cols=1, shared_xaxes=True,
        subplot_titles=("Historical Share Price", "Historical Revenue"),
        vertical_spacing=.3
    )
    
    stock_data_specific = stock_data[stock_data.Date <= '2021-06-14']
    revenue_data_specific = revenue_data[revenue_data.Date <= '2021-04-30']
    
    fig.add_trace(
        go.Scatter(
            x=pd.to_datetime(stock_data_specific.Date, infer_datetime_format=True),
            y=stock_data_specific.Close.astype(float),
            name="Share Price"
        ),
        row=1, col=1
    )
    
    fig.add_trace(
        go.Scatter(
            x=pd.to_datetime(revenue_data_specific.Date, infer_datetime_format=True),
            y=revenue_data_specific.Revenue.astype(float),
            name="Revenue"
        ),
        row=2, col=1
    )
    
    fig.update_xaxes(title_text="Date", row=1, col=1)
    fig.update_xaxes(title_text="Date", row=2, col=1)
    fig.update_yaxes(title_text="Price ($US)", row=1, col=1)
    fig.update_yaxes(title_text="Revenue ($US Millions)", row=2, col=1)
    
    fig.update_layout(
        showlegend=False,
        height=900,
        title=stock,
        xaxis_rangeslider_visible=True
    )
    
    fig.show()
    fig_html = fig.to_html()
    display(HTML(fig_html))

# Question 1 : Tesla stock data

tesla = yf.Ticker("TSLA")
tesla_data = tesla.history(period="max").reset_index()


# Question 2 : Tesla revenue

url_tesla_revenue = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-PY0220EN-SkillsNetwork/labs/project/tesla_revenue.html"
tesla_html = requests.get(url_tesla_revenue).text
soup_tesla = BeautifulSoup(tesla_html, "html.parser")

tesla_revenue = pd.DataFrame(columns=["Date","Revenue"])
table = soup_tesla.find_all("tbody")[1]

for row in table.find_all("tr"):
    cols = row.find_all("td")
    date = cols[0].text.strip()
    revenue = cols[1].text.strip().replace("$","").replace(",","")
    tesla_revenue = pd.concat([tesla_revenue, pd.DataFrame({"Date":[date],"Revenue":[revenue]})], ignore_index=True)

tesla_revenue["Revenue"] = tesla_revenue["Revenue"].astype(float)
tesla_revenue["Date"] = pd.to_datetime(tesla_revenue["Date"])


# Question 3 : GameStop stock data

gme_data = yf.Ticker("GME").history(period="max").reset_index()


# Question 4 : GameStop revenue

url_gme_revenue = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-PY0220EN-SkillsNetwork/labs/project/gme_revenue.html"
gme_html = requests.get(url_gme_revenue).text
soup_gme = BeautifulSoup(gme_html, "html.parser")

gme_revenue = pd.DataFrame(columns=["Date","Revenue"])
table_gme = soup_gme.find_all("tbody")[0]

for row in table_gme.find_all("tr"):
    cols = row.find_all("td")
    date = cols[0].text.strip()
    revenue = cols[1].text.strip().replace("$","").replace(",","")
    gme_revenue = pd.concat([gme_revenue, pd.DataFrame({"Date":[date],"Revenue":[revenue]})], ignore_index=True)

gme_revenue["Revenue"] = gme_revenue["Revenue"].astype(float)
gme_revenue["Date"] = pd.to_datetime(gme_revenue["Date"])


# Question 5 : Graphique Tesla

make_graph(tesla_data, tesla_revenue, "Tesla")

# Question 6 : Graphique GameStop

make_graph(gme_data, gme_revenue, "GameStop")
