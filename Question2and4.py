!pip install yfinance
!pip install bs4
!pip install nbformat
!pip install --upgrade plotly
import yfinance as yf
import requests
from bs4 import BeautifulSoup
import pandas as pd

# Step 1: Get HTML from the URL
url = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-PY0220EN-SkillsNetwork/labs/project/revenue.htm"
response = requests.get(url)
html_data = response.text

# Step 2: Parse with BeautifulSoup
soup = BeautifulSoup(html_data, 'html.parser')

# Step 3: Locate the correct table (second table on the page)
tables = soup.find_all('table')
gme_table = tables[1]  # Second table has Tesla revenue

# Step 4: Extract data manually
gme_revenue = pd.DataFrame(columns=["Date", "Revenue"])

for row in gme_table.tbody.find_all("tr"):
    cols = row.find_all("td")
    if len(cols) == 2:
        date = cols[0].text.strip()
        revenue = cols[1].text.strip()
        gme_revenue = pd.concat([gme_revenue, pd.DataFrame([[date, revenue]], columns=["Date", "Revenue"])], ignore_index=True)

# Step 5: Clean Revenue column
gme_revenue["Revenue"] = gme_revenue["Revenue"].str.replace(',|\$', '', regex=True)

# Step 6: Drop empty or null values
gme_revenue.dropna(inplace=True)
gme_revenue = gme_revenue[gme_revenue["Revenue"] != ""]

# Step 7: Display last 5 rows
tesla_revenue.tail()
