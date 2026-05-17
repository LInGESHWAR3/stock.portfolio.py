"""
portfolio.py — Core portfolio management logic
"""

from dataclasses import dataclass, field
from stocks import get_price, get_company_name, is_valid_ticker


# ── Data model ──────────────────────────────────────────────────────────────

@dataclass
class Holding:
    """Represents a single stock position in the portfolio."""
    ticker: str
    company: str
    shares: float
    avg_buy_price: float          # weighted average cost basis

    @property
    def current_price(self) -> float:
        return get_price(self.ticker) or 0.0

    @property
    def current_value(self) -> float:
        return self.shares * self.current_price

    @property
    def cost_basis(self) -> float:
        return self.shares * self.avg_buy_price

    @property
    def gain_loss(self) -> float:
        return self.current_value - self.cost_basis

    @property
    def gain_loss_pct(self) -> float:
        if self.cost_basis == 0:
            return 0.0
        return (self.gain_loss / self.cost_basis) * 100


# ── Portfolio class ─────────────────────────────────────────────────────────

class Portfolio:
    """Manages a collection of stock holdings."""

    def __init__(self, owner: str = "My Portfolio") -> None:
        self.owner: str = owner
        self._holdings: dict[str, Holding] = {}   # keyed by ticker

    # ── Mutators ────────────────────────────────────────────────────────────

    def add_stock(self, ticker: str, shares: float, buy_price: float) -> str:
        """
        Buy shares of a stock.
        Returns a status message.
        Raises ValueError for invalid inputs.
        """
        ticker = ticker.upper()

        if not is_valid_ticker(ticker):
            raise ValueError(
                f"'{ticker}' is not a recognised stock. "
                f"Use option 5 to see available stocks."
            )
        if shares <= 0:
            raise ValueError("Number of shares must be greater than zero.")
        if buy_price <= 0:
            raise ValueError("Buy price must be greater than zero.")

        if ticker in self._holdings:
            existing = self._holdings[ticker]
            # Weighted-average cost basis
            total_shares = existing.shares + shares
            total_cost   = existing.cost_basis + (shares * buy_price)
            existing.avg_buy_price = total_cost / total_shares
            existing.shares        = total_shares
            return (
                f"✔  Added {shares:.2f} more shares of {ticker}. "
                f"You now hold {existing.shares:.2f} shares "
                f"(avg cost ₹{existing.avg_buy_price:.2f})."
            )
        else:
            self._holdings[ticker] = Holding(
                ticker        = ticker,
                company       = get_company_name(ticker),
                shares        = shares,
                avg_buy_price = buy_price,
            )
            return (
                f"✔  Purchased {shares:.2f} shares of "
                f"{get_company_name(ticker)} ({ticker}) "
                f"at ₹{buy_price:.2f} each."
            )

    def remove_stock(self, ticker: str, shares: float | None = None) -> str:
        """
        Sell shares (or the full position) of a stock.
        Returns a status message.
        Raises ValueError for invalid inputs.
        """
        ticker = ticker.upper()

        if ticker not in self._holdings:
            raise ValueError(
                f"'{ticker}' is not in your portfolio. "
                f"Use option 2 to view your holdings."
            )

        holding = self._holdings[ticker]

        if shares is None or shares >= holding.shares:
            # Sell entire position
            removed = self._holdings.pop(ticker)
            return (
                f"✔  Sold all {removed.shares:.2f} shares of "
                f"{removed.company} ({ticker})."
            )
        elif shares <= 0:
            raise ValueError("Shares to sell must be greater than zero.")
        else:
            holding.shares -= shares
            return (
                f"✔  Sold {shares:.2f} shares of {ticker}. "
                f"Remaining: {holding.shares:.2f} shares."
            )

    # ── Queries ─────────────────────────────────────────────────────────────

    def get_holdings(self) -> list[Holding]:
        """Return all holdings sorted alphabetically by ticker."""
        return sorted(self._holdings.values(), key=lambda h: h.ticker)

    def is_empty(self) -> bool:
        return len(self._holdings) == 0

    def total_invested(self) -> float:
        return sum(h.cost_basis for h in self._holdings.values())

    def total_current_value(self) -> float:
        return sum(h.current_value for h in self._holdings.values())

    def total_gain_loss(self) -> float:
        return self.total_current_value() - self.total_invested()

    def total_gain_loss_pct(self) -> float:
        invested = self.total_invested()
        if invested == 0:
            return 0.0
        return (self.total_gain_loss() / invested) * 100

    def summary(self) -> dict:
        """Return a dict with high-level portfolio stats."""
        return {
            "holdings_count" : len(self._holdings),
            "total_invested"  : self.total_invested(),
            "total_value"     : self.total_current_value(),
            "total_gain_loss" : self.total_gain_loss(),
            "gain_loss_pct"   : self.total_gain_loss_pct(),
        }
