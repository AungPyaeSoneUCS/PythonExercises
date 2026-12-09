"""Normal 42 - Extract Money Amounts

Parse currency symbols, thousands separators and codes.

Run:
    python regex_ner_money.py
"""
import re

TEXT = ("The laptop costs $1,249.99, the mouse is 25 USD, and shipping is "
        "€12.50. A premium plan costs £99 and a budget plan costs $5.")

PATTERN = re.compile(
    r"(?P<symbol>[$€£])?\s*(?P<amount>\d[\d,]*(?:\.\d+)?)\s*(?P<code>USD|EUR|GBP)?"
)
SYMBOL_TO_CODE = {"$": "USD", "€": "EUR", "£": "GBP"}


def extract(text):
    results = []
    for match in PATTERN.finditer(text):
        symbol = match.group("symbol")
        code = match.group("code")
        currency = SYMBOL_TO_CODE.get(symbol) or code
        if not currency:
            continue
        amount = float(match.group("amount").replace(",", ""))
        results.append((amount, currency))
    return results


def main():
    for amount, currency in extract(TEXT):
        print(f"{currency} {amount:,.2f}")
    print("Total USD:", round(sum(amount for amount, currency in extract(TEXT) if currency == "USD"), 2))
    return extract(TEXT)


if __name__ == "__main__":
    main()
