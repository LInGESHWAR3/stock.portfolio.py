"""
stocks.py — Stock price data and company metadata
"""

# ── Static stock price dictionary ──────────────────────────────────────────
STOCK_PRICES: dict[str, float] = {
    "AAPL": 180.00,
    "TSLA": 250.00,
    "GOOG": 140.00,
    "MSFT": 330.00,
    "AMZN": 145.00,
}

# ── Company display names ───────────────────────────────────────────────────
COMPANY_NAMES: dict[str, str] = {
    "AAPL": "Apple Inc.",
    "TSLA": "Tesla Inc.",
    "GOOG": "Alphabet Inc.",
    "MSFT": "Microsoft Corp.",
    "AMZN": "Amazon.com Inc.",
}


def get_price(ticker: str) -> float | None:
    """Return the current price for a ticker, or None if not found."""
    return STOCK_PRICES.get(ticker.upper())


def get_company_name(ticker: str) -> str:
    """Return the company name for a ticker."""
    return COMPANY_NAMES.get(ticker.upper(), "Unknown Company")


def is_valid_ticker(ticker: str) -> bool:
    """Check whether a ticker symbol exists in our market data."""
    return ticker.upper() in STOCK_PRICES


def list_available_stocks() -> list[tuple[str, str, float]]:
    """Return list of (ticker, company_name, price) tuples, sorted by ticker."""
    return [
        (ticker, COMPANY_NAMES[ticker], STOCK_PRICES[ticker])
        for ticker in sorted(STOCK_PRICES)
    ]
