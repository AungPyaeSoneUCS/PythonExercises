candidates = {}
while True:
    vote = input("Vote for a candidate (or 'done'): ").lower()
    if vote == "done":
        break
    candidates[vote] = candidates.get(vote, 0) + 1
print("Results:", candidates)
print("Winner:", max(candidates, key=candidates.get) if candidates else "No votes")
