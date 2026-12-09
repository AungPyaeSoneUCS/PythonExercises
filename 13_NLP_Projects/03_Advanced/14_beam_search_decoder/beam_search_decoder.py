"""Advanced 14 - Beam Search Decoder

Decode the highest scoring sequence with beam search.

Run:
    python beam_search_decoder.py
"""
import math

STEPS = [
    {"<s>": 1.0},
    {"the": 0.6, "a": 0.3, "cat": 0.1},
    {"cat": 0.5, "dog": 0.3, "mat": 0.2},
    {"sat": 0.7, "slept": 0.3},
    {"</s>": 1.0},
]
BEAM = 3


def beam_search(steps, beam_width=BEAM):
    beams = [(["<s>"], 0.0)]
    history = []
    for step in steps[1:]:
        candidates = []
        for tokens, score in beams:
            for token, probability in step.items():
                candidates.append((tokens + [token], score + math.log(probability)))
        candidates.sort(key=lambda item: item[1], reverse=True)
        beams = candidates[:beam_width]
        history.append([(" ".join(tokens), score) for tokens, score in beams])
    return beams, history


def main():
    beams, history = beam_search(STEPS)
    for index, snapshot in enumerate(history, 1):
        print(f"Step {index}:")
        for tokens, score in snapshot:
            print(f"  {score:7.3f}  {tokens}")
    print("Best sequence:", " ".join(beams[0][0]))
    print("Best log probability:", round(beams[0][1], 3))
    return beams


if __name__ == "__main__":
    main()
