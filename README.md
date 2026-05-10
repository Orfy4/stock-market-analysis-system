# 📈 Stock Market Analysis System

A web-based application developed using **Streamlit** that allows users to view and analyze stock market data with simple visualizations and basic stock information.

## 👥 Team Members

| Name | ID | Role |
|------|-----|------|
| Ahmed Tarek Orfy | 202006385 | Project Lead / Backend Developer (API Integration) |
| Jana Mohamed | 202206738 | Data Processing & Analysis |
| Sara Ahmed | 202206912 | Visualization Developer |
| Mina Heshmat | 202207036 | UI Developer / Tester |

## 🎯 Project Overview

This project is a simple academic application that demonstrates:
- Stock market data collection and display
- Interactive web application development
- Stock price trend visualization
- User-friendly interface design

## ✨ Features

- 🔍 Search for stock symbols (e.g., AAPL, GOOGL, MSFT, TSLA)
- 💰 Display current stock price and daily change
- 📊 Interactive line charts showing price trends
- 📅 View historical data (Last 7 Days or Last 1 Month)
- 📈 Key metrics: Open, High, Low, Volume
- ⚠️ Error handling for invalid stock symbols

## 🛠️ Technologies Used

- **Frontend & Backend**: Streamlit
- **Programming Language**: Python 3.x
- **Libraries**:
  - `streamlit` - Web application framework
  - `yfinance` - Stock data API
  - `pandas` - Data handling and processing
  - `plotly` - Interactive visualizations

## 📋 Requirements

Make sure you have Python 3.7 or higher installed.

### Install Dependencies

```bash
pip install -r requirements.txt
```

## 🚀 How to Run

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd <repository-name>
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   streamlit run app.py
   ```

4. **Access the application**
   - The app will automatically open in your default browser
   - Or navigate to `http://localhost:8501`

## 📖 How to Use

1. Enter a stock symbol in the input field (e.g., AAPL for Apple Inc.)
2. Select the time period (Last 7 Days or Last 1 Month)
3. Click the "🔍 Search Stock" button
4. View the stock information, chart, and historical data

### Popular Stock Symbols for Testing

- **AAPL** - Apple Inc.
- **GOOGL** - Alphabet Inc. (Google)
- **MSFT** - Microsoft Corporation
- **TSLA** - Tesla Inc.
- **AMZN** - Amazon.com Inc.
- **META** - Meta Platforms Inc. (Facebook)

## 📊 System Workflow

```
User Input → API Request → Data Processing → Visualization → Display
```

1. User enters a stock symbol
2. System retrieves data from Yahoo Finance API
3. Data is processed using Pandas
4. Charts are generated using Plotly
5. Results are displayed on the web interface

## 🧪 Testing

The application has been tested with:
- ✅ Valid stock symbols (AAPL, GOOGL, MSFT, etc.)
- ✅ Invalid stock symbols (error handling)
- ✅ Different time periods (7 days, 1 month)
- ✅ Chart accuracy and responsiveness

## 📁 Project Structure

```
stock-market-analysis/
│
├── app.py              # Main application file
├── requirements.txt    # Python dependencies
└── README.md          # Project documentation
```

## 🎓 Academic Context

This project was developed as part of an academic assignment to demonstrate:
- Understanding of stock market data handling
- Web application development skills
- Data visualization techniques
- Team collaboration and task allocation

**Instructor**: Dr. Khalaf  
**Level**: Simple  
**Team Size**: 4 members

## 📝 License

This project is developed for educational purposes.

## 🙏 Acknowledgments

- **Streamlit** - For the amazing web framework
- **Yahoo Finance API** - For providing free stock market data
- **Dr. Khalaf** - For project guidance

---

**Developed with ❤️ by Team Stock Analysis**
