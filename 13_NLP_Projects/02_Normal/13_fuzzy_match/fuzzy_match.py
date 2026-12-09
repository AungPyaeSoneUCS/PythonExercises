"""Normal 13 - Fuzzy String Matching

Rank candidate strings by how closely they match a query.

Run:
    python fuzzy_match.py
"""
from difflib import SequenceMatcher, get_close_matches

QUERY = "langauge"
CANDIDATES = ["language", "luggage", "linguistics", "languid", "league", "message"]


def score(query, candidate):
    return SequenceMatcher(None, query, candidate).ratio()


def main():
    ranked = sorted(((score(QUERY, item), item) for item in CANDIDATES), reverse=True)
    print("Query:", QUERY)
    for value, candidate in ranked:
        print(f"  {candidate:<12} {value:.3f}")
    print("Closest:", get_close_matches(QUERY, CANDIDATES, n=2, cutoff=0.5))
    return ranked


if __name__ == "__main__":
    main()
