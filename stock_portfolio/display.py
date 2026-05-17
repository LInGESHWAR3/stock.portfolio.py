"""
display.py — All screen-rendering functions (view portfolio, market list, summary)
"""

from portfolio import Portfolio, Holding
from stocks   import list_available_stocks
from utils    import (
    Colour, c, header, divider,
    fmt_currency, fmt_pct, fmt_gain,
    print_table_row, info, warn
)


# ── View portfolio ────────────────────────────────────────────────────────────
def show_portfolio(portfolio: Portfolio) -> None:
    header(f"📊  {portfolio.owner}  —  Holdings")

    if portfolio.is_empty():
        warn("Your portfolio is empty. Use option 1 to buy stocks.")
        print()
        return

    # Column widths
    W = [7, 18, 8, 10, 10, 12, 10]
    _print_portfolio_header(W)

    for h in portfolio.get_holdings():
        _print_holding_row(h, W)

    _print_portfolio_footer(portfolio)


def _print_portfolio_header(W: list[int]) -> None:
    divider()
    cols = ["TICKER", "COMPANY", "SHARES", "AVG COST", "CUR PRICE", "CUR VALUE", "GAIN/LOSS"]
    row = ""
    for i, (col, w) in enumerate(zip(cols, W)):
        cell = col.ljust(w) if i == 0 else col.rjust(w)
        row += c(cell, Colour.BOLD + Colour.WHITE) + "  "
    print(row)
    divider()


def _print_holding_row(h: Holding, W: list[int]) -> None:
    gl_str = fmt_gain(h.gain_loss)
    pct_str = fmt_pct(h.gain_loss_pct)

    cols = [
        h.ticker,
        h.company[:17],
        f"{h.shares:.2f}",
        f"₹{h.avg_buy_price:,.2f}",
        f"₹{h.current_price:,.2f}",
        f"₹{h.current_value:,.2f}",
    ]
    W_sub = W[:-1]
    row = ""
    for i, (col, w) in enumerate(zip(cols, W_sub)):
        colour = Colour.CYAN if i == 0 else Colour.RESET
        cell = str(col).ljust(w) if i == 0 else str(col).rjust(w)
        row += f"{colour}{cell}{Colour.RESET}  "
    # Gain/Loss with colour inline
    row += gl_str + "  " + c(f"({pct_str})", Colour.DIM)
    print(row)


def _print_portfolio_footer(portfolio: Portfolio) -> None:
    divider()
    s = portfolio.summary()
    indent = " " * 2
    print(f"{indent}{'Holdings:':<20} {s['holdings_count']}")
    print(f"{indent}{'Total Invested:':<20} {c(fmt_currency(s['total_invested']), Colour.WHITE)}")
    print(f"{indent}{'Current Value:':<20} {c(fmt_currency(s['total_value']),    Colour.WHITE)}")
    print(
        f"{indent}{'Overall Gain/Loss:':<20} "
        f"{fmt_gain(s['total_gain_loss'])}  "
        f"({fmt_pct(s['gain_loss_pct'])})"
    )
    divider()
    print()


# ── Available stocks ──────────────────────────────────────────────────────────
def show_available_stocks() -> None:
    header("📈  Market Data  —  Available Stocks")
    divider()
    W = [10, 22, 12]
    cols = ["TICKER", "COMPANY", "PRICE"]
    row = ""
    for i, (col, w) in enumerate(zip(cols, W)):
        cell = col.ljust(w) if i == 0 else col.rjust(w)
        row += c(cell, Colour.BOLD + Colour.WHITE) + "  "
    print(row)
    divider()

    for ticker, company, price in list_available_stocks():
        cols = [ticker, company, fmt_currency(price)]
        row = ""
        for i, (col, w) in enumerate(zip(cols, W)):
            colour = Colour.CYAN if i == 0 else Colour.RESET
            cell = str(col).ljust(w) if i == 0 else str(col).rjust(w)
            row += f"{colour}{cell}{Colour.RESET}  "
        print(row)

    divider()
    info("Prices are simulated and fixed for this session.")
    print()


# ── Summary card ──────────────────────────────────────────────────────────────
def show_summary(portfolio: Portfolio) -> None:
    header("💼  Portfolio Summary")

    if portfolio.is_empty():
        warn("Your portfolio is empty.")
        print()
        return

    s = portfolio.summary()
    gl_colour = Colour.GREEN if s["total_gain_loss"] >= 0 else Colour.RED

    rows = [
        ("Total Stocks Owned",   str(s["holdings_count"])),
        ("Total Capital Invested", fmt_currency(s["total_invested"])),
        ("Current Market Value",   fmt_currency(s["total_value"])),
        ("Overall Gain / Loss",
         c(fmt_gain(s["total_gain_loss"]) + f"  ({fmt_pct(s['gain_loss_pct'])})", gl_colour)),
    ]

    for label, value in rows:
        print(f"  {c(label + ':', Colour.WHITE):<38} {value}")

    print()
    best  = max(portfolio.get_holdings(), key=lambda h: h.gain_loss_pct)
    worst = min(portfolio.get_holdings(), key=lambda h: h.gain_loss_pct)
    print(f"  {c('Best Performer  :', Colour.GREEN):<38} "
          f"{best.ticker} ({fmt_pct(best.gain_loss_pct)})")
    print(f"  {c('Worst Performer :', Colour.RED):<38} "
          f"{worst.ticker} ({fmt_pct(worst.gain_loss_pct)})")

    divider()
    print()
