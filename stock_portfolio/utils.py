"""
utils.py — Display helpers, formatting, and safe input utilities
"""

from __future__ import annotations

# ── ANSI colour codes ────────────────────────────────────────────────────────
class Colour:
    RESET  = "\033[0m"
    BOLD   = "\033[1m"
    GREEN  = "\033[92m"
    RED    = "\033[91m"
    YELLOW = "\033[93m"
    CYAN   = "\033[96m"
    WHITE  = "\033[97m"
    DIM    = "\033[2m"


def c(text: str, colour: str) -> str:
    """Wrap text in an ANSI colour code."""
    return f"{colour}{text}{Colour.RESET}"


# ── Layout helpers ───────────────────────────────────────────────────────────
LINE_WIDTH = 62

def divider(char: str = "─") -> None:
    print(c(char * LINE_WIDTH, Colour.DIM))

def header(title: str) -> None:
    print()
    divider("═")
    print(c(f"  {title}", Colour.BOLD + Colour.CYAN))
    divider("═")


# ── Number formatting ────────────────────────────────────────────────────────
def fmt_currency(amount: float, symbol: str = "₹") -> str:
    return f"{symbol}{amount:,.2f}"

def fmt_pct(value: float) -> str:
    sign = "+" if value >= 0 else ""
    colour = Colour.GREEN if value >= 0 else Colour.RED
    return c(f"{sign}{value:.2f}%", colour)

def fmt_gain(amount: float) -> str:
    sign   = "+" if amount >= 0 else ""
    colour = Colour.GREEN if amount >= 0 else Colour.RED
    return c(f"{sign}₹{amount:,.2f}", colour)


# ── Table printing ────────────────────────────────────────────────────────────
def print_table_row(cols: list[str], widths: list[int], colours: list[str] | None = None) -> None:
    row = ""
    for i, (col, w) in enumerate(zip(cols, widths)):
        colour = colours[i] if colours else Colour.RESET
        cell = str(col).ljust(w) if i == 0 else str(col).rjust(w)
        row += f"{colour}{cell}{Colour.RESET}  "
    print(row)


# ── Safe input helpers ───────────────────────────────────────────────────────
def input_str(prompt: str) -> str:
    """Read a non-empty string from the user."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print(c("  ⚠  Input cannot be empty. Please try again.", Colour.YELLOW))


def input_float(prompt: str, min_val: float = 0.0) -> float | None:
    """
    Read a positive float from the user.
    Returns None if the user types 'cancel'.
    """
    while True:
        raw = input(prompt).strip()
        if raw.lower() == "cancel":
            return None
        try:
            value = float(raw)
            if value <= min_val:
                print(c(f"  ⚠  Value must be greater than {min_val}. Try again or type 'cancel'.", Colour.YELLOW))
            else:
                return value
        except ValueError:
            print(c("  ⚠  Please enter a valid number (e.g. 10 or 10.5).", Colour.YELLOW))


def input_choice(prompt: str, valid: list[str]) -> str:
    """Keep asking until the user picks from `valid`."""
    while True:
        choice = input(prompt).strip().upper()
        if choice in [v.upper() for v in valid]:
            return choice
        print(c(f"  ⚠  Invalid choice. Options: {', '.join(valid)}", Colour.YELLOW))


# ── Misc ─────────────────────────────────────────────────────────────────────
def success(msg: str) -> None:
    print(c(f"\n  {msg}", Colour.GREEN))

def error(msg: str) -> None:
    print(c(f"\n  ✖  {msg}", Colour.RED))

def info(msg: str) -> None:
    print(c(f"  ℹ  {msg}", Colour.CYAN))

def warn(msg: str) -> None:
    print(c(f"  ⚠  {msg}", Colour.YELLOW))
