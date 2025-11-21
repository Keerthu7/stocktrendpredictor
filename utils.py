import yfinance as yf
import matplotlib.pyplot as plt
import streamlit as st
import pandas as pd

def get_stock_data(symbol, start_date, end_date):
    try:
        data = yf.download(symbol, start=start_date, end=end_date)
        if data.empty:
            return None
        return data
    except:
        return None

def plot_trend(data):
    fig, ax = plt.subplots(figsize=(10,5))
    colors = ['green' if data['Close'].iloc[i] >= data['Close'].iloc[i-1] else 'red' 
              for i in range(1, len(data))]
    ax.plot(data.index, data['Close'], color='blue', label='Close Price')
    ax.scatter(data.index[1:], data['Close'][1:], c=colors, label='Up/Down')
    ax.set_title('Stock Price Trend')
    ax.set_xlabel('Date')
    ax.set_ylabel('Price')
    ax.legend()
    ax.grid(True)
    st.pyplot(fig)
