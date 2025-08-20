!pip install yfinance --quiet
!pip install matplotlib
!pip install bs4
!pip install nbformat
!pip install --upgrade plotly
# Step 2: Import libraries
import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

# Step 3: Download Tesla stock data (GME)
gme_ticker = yf.Ticker("GME")
gme_ticker = gme_ticker.history(period="max")

# Step 4: Reset index to make 'Date' a column
gme_data.reset_index(inplace=True)

# Step 5: Filter data to only include dates up to June 30, 2021
gme_data = gme_data[gme_data['Date'] <= '2021-06-30']

# Step 6: Define the make_graph function
def make_graph(stock_data, stock_symbol, title):
    plt.figure(figsize=(12,6))
    plt.plot(stock_data['Date'], stock_data['Close'], label=f'{stock_symbol} Closing Price', color='blue')
    plt.title(title)
    plt.xlabel('Date')
    plt.ylabel('Closing Price (USD)')
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.show()

# Step 7: Plot the graph with Tesla data and title
make_graph(gme_data, 'GME', 'GameStop Stock Price (Up to June 2021)')
