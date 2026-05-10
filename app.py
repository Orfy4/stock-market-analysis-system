"""
Stock Market Analysis System
Developed using Streamlit

Team Members:
- Ahmed Tarek Orfy (202006385) - Project Lead / Backend Developer (API Integration)
- Jana Mohamed (202206738) - Data Processing & Analysis
- Sara Ahmed (202206912) - Visualization Developer
- Mina Heshmat (202207036) - UI Developer / Tester
"""

import streamlit as st
import yfinance as yf
import pandas as pd
import plotly.graph_objects as go
from datetime import datetime, timedelta

# ============================================================================
# PAGE CONFIGURATION
# ============================================================================
st.set_page_config(
    page_title="Stock Market Analysis System",
    page_icon="📈",
    layout="wide"
)

# ============================================================================
# TITLE AND HEADER
# Developer: Mina Heshmat (UI Developer)
# ============================================================================
st.title("📈 Stock Market Analysis System")
st.markdown("---")

# ============================================================================
# USER INPUT SECTION
# Developer: Ahmed Tarek Orfy & Mina Heshmat
# ============================================================================
col1, col2 = st.columns([2, 1])

with col1:
    stock_symbol = st.text_input(
        "Enter Stock Symbol (e.g., AAPL, GOOGL, MSFT, TSLA):",
        value="AAPL"
    ).upper()

with col2:
    time_period = st.selectbox(
        "Select Time Period:",
        ["Last 7 Days", "Last 1 Month"]
    )

# Convert time period to days
if time_period == "Last 7 Days":
    days = 7
else:
    days = 30

# Search button
search_button = st.button("🔍 Search Stock", type="primary")

# ============================================================================
# MAIN FUNCTIONALITY
# ============================================================================
if search_button:
    if not stock_symbol:
        st.error("⚠️ Please enter a stock symbol!")
    else:
        try:
            # ================================================================
            # DATA FETCHING
            # Developer: Ahmed Tarek Orfy (API Integration & Core Logic)
            # ================================================================
            with st.spinner(f"Fetching data for {stock_symbol}..."):
                # Create ticker object
                stock = yf.Ticker(stock_symbol)
                
                # Get stock info
                info = stock.info
                
                # Calculate date range
                end_date = datetime.now()
                start_date = end_date - timedelta(days=days)
                
                # Fetch historical data
                hist_data = stock.history(start=start_date, end=end_date)
                
                # Validate data
                if hist_data.empty:
                    st.error(f"❌ No data found for symbol '{stock_symbol}'. Please check the symbol and try again.")
                else:
                    # ========================================================
                    # DATA PROCESSING
                    # Developer: Jana Mohamed (Data Processing & Analysis)
                    # ========================================================
                    
                    # Extract current price (latest close price)
                    current_price = hist_data['Close'].iloc[-1]
                    
                    # Extract key metrics
                    open_price = hist_data['Open'].iloc[-1]
                    high_price = hist_data['High'].max()
                    low_price = hist_data['Low'].min()
                    volume = hist_data['Volume'].iloc[-1]
                    
                    # Calculate daily change
                    if len(hist_data) > 1:
                        prev_close = hist_data['Close'].iloc[-2]
                        daily_change = current_price - prev_close
                        daily_change_pct = (daily_change / prev_close) * 100
                    else:
                        daily_change = 0
                        daily_change_pct = 0
                    
                    # ========================================================
                    # DISPLAY STOCK INFORMATION
                    # Developer: Mina Heshmat (UI Developer)
                    # ========================================================
                    st.success(f"✅ Data retrieved successfully for **{stock_symbol}**")
                    
                    # Stock name and current price
                    stock_name = info.get('longName', stock_symbol)
                    st.header(f"{stock_name} ({stock_symbol})")
                    
                    # Current price with color indicator
                    if daily_change >= 0:
                        st.metric(
                            "Current Price",
                            f"${current_price:.2f}",
                            f"+${daily_change:.2f} (+{daily_change_pct:.2f}%)"
                        )
                    else:
                        st.metric(
                            "Current Price",
                            f"${current_price:.2f}",
                            f"${daily_change:.2f} ({daily_change_pct:.2f}%)"
                        )
                    
                    st.markdown("---")
                    
                    # Key metrics in columns
                    col1, col2, col3, col4 = st.columns(4)
                    
                    with col1:
                        st.metric("Open", f"${open_price:.2f}")
                    with col2:
                        st.metric("High", f"${high_price:.2f}")
                    with col3:
                        st.metric("Low", f"${low_price:.2f}")
                    with col4:
                        st.metric("Volume", f"{volume:,.0f}")
                    
                    st.markdown("---")
                    
                    # ========================================================
                    # VISUALIZATION
                    # Developer: Sara Ahmed (Visualization Developer)
                    # ========================================================
                    st.subheader(f"📊 Price Trend - {time_period}")
                    
                    # Create interactive line chart using Plotly
                    fig = go.Figure()
                    
                    fig.add_trace(go.Scatter(
                        x=hist_data.index,
                        y=hist_data['Close'],
                        mode='lines',
                        name='Close Price',
                        line=dict(color='#1f77b4', width=2),
                        hovertemplate='<b>Date</b>: %{x|%Y-%m-%d}<br>' +
                                      '<b>Price</b>: $%{y:.2f}<br>' +
                                      '<extra></extra>'
                    ))
                    
                    fig.update_layout(
                        title=f"{stock_symbol} Stock Price Trend",
                        xaxis_title="Date",
                        yaxis_title="Price (USD)",
                        hovermode='x unified',
                        template='plotly_white',
                        height=500
                    )
                    
                    st.plotly_chart(fig, use_container_width=True)
                    
                    # ========================================================
                    # HISTORICAL DATA TABLE
                    # Developer: Jana Mohamed (Data Processing)
                    # ========================================================
                    st.subheader(f"📅 Historical Data - {time_period}")
                    
                    # Prepare display dataframe
                    display_df = hist_data[['Open', 'High', 'Low', 'Close', 'Volume']].copy()
                    display_df = display_df.round(2)
                    display_df.index = display_df.index.strftime('%Y-%m-%d')
                    
                    # Display in reverse order (most recent first)
                    st.dataframe(display_df.iloc[::-1], use_container_width=True)
        
        except Exception as e:
            # ================================================================
            # ERROR HANDLING
            # Developer: Ahmed Tarek Orfy (Backend Developer)
            # ================================================================
            st.error(f"❌ Error: {str(e)}")
            st.info("💡 Please check if the stock symbol is correct and try again.")

# ============================================================================
# FOOTER
# Developer: Mina Heshmat (UI Developer)
# ============================================================================
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: gray;'>
    <p>Stock Market Analysis System | Developed with Streamlit</p>
    <p>Team: Ahmed Tarek Orfy, Jana Mohamed, Sara Ahmed, Mina Heshmat</p>
</div>
""", unsafe_allow_html=True)
