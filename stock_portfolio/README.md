# 📈 Stock Portfolio Tracker

A beginner-friendly, menu-driven Python project that lets you manage a
simulated stock portfolio — buy shares, sell shares, track gains/losses,
and view a live summary of your investments.

---

## 📁 Project Structure

```
stock_portfolio/
│
├── main.py         # Entry point — menu loop & user interaction
├── portfolio.py    # Core logic — Portfolio & Holding classes
├── stocks.py       # Market data — prices & company names
├── display.py      # All display/rendering functions
├── utils.py        # Formatting helpers & safe input utilities
└── README.md       # This file
```

---

## 🚀 How to Run

**Requirements:** Python 3.10 or higher (no external libraries needed).

```bash
cd stock_portfolio
python main.py
```

---

## 🧭 Menu Options

| Option | Feature                          |
|--------|----------------------------------|
| 1      | Buy / Add Stock                  |
| 2      | View Portfolio (detailed table)  |
| 3      | Sell / Remove Stock (all or partial) |
| 4      | Portfolio Summary (best/worst performers) |
| 5      | View Available Stocks & Prices   |
| 6      | Rename Portfolio                 |
| 7      | Exit                             |

---

## 📊 Supported Stocks

| Ticker | Company        | Price   |
|--------|----------------|---------|
| AAPL   | Apple Inc.     | ₹180.00 |
| AMZN   | Amazon.com Inc.| ₹145.00 |
| GOOG   | Alphabet Inc.  | ₹140.00 |
| MSFT   | Microsoft Corp.| ₹330.00 |
| TSLA   | Tesla Inc.     | ₹250.00 |

---

## 🏗️ Architecture Overview

```
main.py
 └── reads user input → dispatches to handlers
       ├── portfolio.py  ← business logic (buy, sell, summarise)
       │    └── stocks.py  ← price lookup & validation
       ├── display.py   ← renders tables & cards to terminal
       └── utils.py     ← safe input, colours, formatting
```

Key design principles applied:
- **Single responsibility** — each module does one thing.
- **Data class** (`Holding`) separates data from behaviour.
- **Weighted-average cost basis** — buying more shares of the same
  stock correctly recalculates your average purchase price.
- **Input validation** — every user input is validated before use;
  errors are caught and shown with helpful messages.
- **No external libraries** — runs on a vanilla Python installation.

---

## 💡 Sample Session

```
  Enter your name to get started: Lingesh

  Welcome, Lingesh! Your portfolio is ready.

  1  Buy / Add Stock
  2  View Portfolio
  ...

  Choose an option [1-7]: 1

  Ticker symbol (e.g. AAPL): TSLA
  Number of shares to buy : 5
  Your buy price per share: 240

  ✔  Purchased 5.00 shares of Tesla Inc. (TSLA) at ₹240.00 each.
```

---

## 🔮 Future Enhancement Ideas

### 🌐 Live Data
- Integrate [Yahoo Finance API](https://pypi.org/project/yfinance/) (`yfinance`) to fetch real-time stock prices instead of the static dictionary.
- Show intra-day price change percentage alongside each holding.

### 💾 Data Persistence
- Save the portfolio to a **JSON file** so data survives between runs.
- Load existing portfolio on start-up and auto-save on exit.
- Export portfolio snapshot to a **CSV** for spreadsheet analysis.

### 📊 Advanced Analytics
- Plot a **portfolio value over time** chart using `matplotlib`.
- Show a **pie chart** of portfolio allocation by stock.
- Calculate portfolio **beta** and **Sharpe ratio**.

### 🔔 Price Alerts
- Let users set a **target price**; alert them when a stock crosses it.
- Support **stop-loss** and **take-profit** thresholds with console warnings.

### 🧾 Transaction History
- Record every buy/sell transaction with a timestamp.
- Show a printable **trade ledger** sorted by date.
- Calculate **realised gains/losses** from closed positions.

### 🧪 Testing
- Add **unit tests** with `pytest` for `Portfolio`, `Holding`, and input validators.
- Mock the stock price dictionary in tests to enable deterministic assertions.

### 🖥️ GUI / Web Interface
- Build a **Tkinter** GUI for a desktop app experience.
- Or expose the logic as a **Flask API** and build a React frontend — similar to the pattern used in the Dairy Day project!

---

## 👨‍💻 Author

Built as a beginner Python portfolio project.  
Language: **Python 3.10+** · Libraries: **None (stdlib only)**
