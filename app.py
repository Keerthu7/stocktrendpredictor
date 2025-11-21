import streamlit as st
from utils import get_stock_data, plot_trend

def main():
    st.title("Stock Price Trend Viewer")
    
    symbol = st.text_input("Enter Stock Symbol (e.g., AAPL):", "AAPL")
    start_date = st.date_input("Start Date", pd.to_datetime("2022-01-01"))
    end_date = st.date_input("End Date", pd.to_datetime("2023-01-01"))
    
    if start_date >= end_date:
        st.error("End date must be after start date")
        return
    
    data = get_stock_data(symbol, start_date, end_date)
    
    if data is None:
        st.warning("No data found. You can upload CSV file instead.")
        uploaded_file = st.file_uploader("Upload CSV", type=["csv"])
        if uploaded_file is not None:
            import pandas as pd
            data = pd.read_csv(uploaded_file, parse_dates=['Date'], index_col='Date')
        else:
            return
    
    st.subheader("Stock Data")
    st.dataframe(data)
    
    st.subheader("Price Trend")
    plot_trend(data)

if __name__ == "__main__":
    main()
