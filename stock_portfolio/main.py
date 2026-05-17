"""
main.py — Stock Portfolio Tracker
Entry point: menu loop + all user-facing interaction flows.

Run:
    python main.py
"""

import sys

from portfolio import Portfolio
from display   import show_portfolio, show_available_stocks, show_summary
from stocks    import is_valid_ticker
from utils     import (
    Colour, c, header, divider, info, success, error, warn,
    input_str, input_float, input_choice
)

# ─────────────────────────────────────────────────────────────────────────────
#  Banner
# ─────────────────────────────────────────────────────────────────────────────

BANNER = r"""
  ╔══════════════════════════════════════════════════════╗
  ║   📈  STOCK PORTFOLIO TRACKER  v1.0                 ║
  ║      Manage • Analyse • Grow your investments        ║
  ╚══════════════════════════════════════════════════════╝
"""

MENU = f"""
  {c('1', Colour.CYAN)}  Buy / Add Stock
  {c('2', Colour.CYAN)}  View Portfolio
  {c('3', Colour.CYAN)}  Sell / Remove Stock
  {c('4', Colour.CYAN)}  Portfolio Summary
  {c('5', Colour.CYAN)}  View Available Stocks & Prices
  {c('6', Colour.CYAN)}  Rename Portfolio
  {c('7', Colour.RED)}  Exit
"""

VALID_CHOICES = ["1", "2", "3", "4", "5", "6", "7"]


# ─────────────────────────────────────────────────────────────────────────────
#  Action handlers
# ─────────────────────────────────────────────────────────────────────────────

def handle_buy(portfolio: Portfolio) -> None:
    header("1️⃣   Buy / Add Stock")
    show_available_stocks()

    print(c("  Enter stock details  (type 'cancel' at any prompt to go back)\n", Colour.DIM))

    ticker = input_str("  Ticker symbol (e.g. AAPL): ").upper()
    if ticker.lower() == "cancel":
        return

    if not is_valid_ticker(ticker):
        error(
            f"'{ticker}' is not a recognised ticker.\n"
            f"  Tip: Use option 5 to see the list of supported stocks."
        )
        return

    shares = input_float("  Number of shares to buy : ", min_val=0)
    if shares is None:
        warn("Purchase cancelled.")
        return

    buy_price = input_float("  Your buy price per share: ", min_val=0)
    if buy_price is None:
        warn("Purchase cancelled.")
        return

    try:
        msg = portfolio.add_stock(ticker, shares, buy_price)
        success(msg)
    except ValueError as e:
        error(str(e))


def handle_view(portfolio: Portfolio) -> None:
    show_portfolio(portfolio)


def handle_sell(portfolio: Portfolio) -> None:
    header("3️⃣   Sell / Remove Stock")

    if portfolio.is_empty():
        warn("Your portfolio is empty — nothing to sell.")
        return

    show_portfolio(portfolio)
    print(c("  (type 'cancel' at any prompt to go back)\n", Colour.DIM))

    ticker = input_str("  Ticker to sell (e.g. AAPL): ").upper()
    if ticker.lower() == "cancel":
        return

    holdings = {h.ticker: h for h in portfolio.get_holdings()}
    if ticker not in holdings:
        error(f"'{ticker}' is not in your portfolio.")
        return

    holding = holdings[ticker]
    info(f"You currently hold {holding.shares:.2f} shares of {holding.ticker}.")

    mode = input_choice(
        "  Sell (A)ll shares or a (P)artial amount? [A/P]: ",
        ["A", "P"]
    )

    shares_to_sell = None
    if mode == "P":
        shares_to_sell = input_float(
            f"  Shares to sell (max {holding.shares:.2f}): ", min_val=0
        )
        if shares_to_sell is None:
            warn("Sale cancelled.")
            return
        if shares_to_sell > holding.shares:
            error(
                f"You only have {holding.shares:.2f} shares — "
                f"cannot sell {shares_to_sell:.2f}."
            )
            return

    try:
        msg = portfolio.remove_stock(ticker, shares_to_sell)
        success(msg)
    except ValueError as e:
        error(str(e))


def handle_summary(portfolio: Portfolio) -> None:
    show_summary(portfolio)


def handle_market(portfolio: Portfolio) -> None:  # noqa: ARG001
    show_available_stocks()


def handle_rename(portfolio: Portfolio) -> None:
    header("6️⃣   Rename Portfolio")
    info(f"Current name: {portfolio.owner}")
    new_name = input_str("  New portfolio name: ")
    portfolio.owner = new_name.strip()
    success(f"Portfolio renamed to '{portfolio.owner}'.")


def handle_exit(portfolio: Portfolio) -> None:  # noqa: ARG001
    header("👋  Thank you for using Stock Portfolio Tracker!")
    print(c("  Happy investing! See you next time.\n", Colour.CYAN))
    sys.exit(0)


# ─────────────────────────────────────────────────────────────────────────────
#  Menu dispatch table
# ─────────────────────────────────────────────────────────────────────────────

HANDLERS = {
    "1": handle_buy,
    "2": handle_view,
    "3": handle_sell,
    "4": handle_summary,
    "5": handle_market,
    "6": handle_rename,
    "7": handle_exit,
}


# ─────────────────────────────────────────────────────────────────────────────
#  Main loop
# ─────────────────────────────────────────────────────────────────────────────

def main() -> None:
    print(c(BANNER, Colour.CYAN + Colour.BOLD))

    # Greet user and name the portfolio
    name = input_str("  Enter your name to get started: ")
    portfolio = Portfolio(owner=f"{name.strip()}'s Portfolio")
    success(f"Welcome, {name.strip()}! Your portfolio is ready.")

    while True:
        print(MENU)
        divider()

        choice = input(
            c("  Choose an option [1-7]: ", Colour.BOLD + Colour.WHITE)
        ).strip()

        if choice not in VALID_CHOICES:
            warn("Invalid option. Please enter a number between 1 and 7.")
            continue

        handler = HANDLERS[choice]
        try:
            handler(portfolio)
        except KeyboardInterrupt:
            print()
            warn("Action interrupted. Returning to main menu.")


# ─────────────────────────────────────────────────────────────────────────────
#  Entry point
# ─────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(c("\n\n  Ctrl+C detected — Goodbye!\n", Colour.YELLOW))
        sys.exit(0)
