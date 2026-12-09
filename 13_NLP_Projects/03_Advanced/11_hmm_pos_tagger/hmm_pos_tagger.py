"""Advanced 11 - HMM Part-of-Speech Tagger

Decode the best tag sequence with the Viterbi algorithm.

Run:
    python hmm_pos_tagger.py
"""
import math

WORDS = ["the", "dog", "sees", "a", "cat"]
STATES = ["DET", "NOUN", "VERB"]
START = {"DET": math.log(0.7), "NOUN": math.log(0.2), "VERB": math.log(0.1)}
TRANSITION = {
    "DET": {"DET": math.log(0.1), "NOUN": math.log(0.8), "VERB": math.log(0.1)},
    "NOUN": {"DET": math.log(0.3), "NOUN": math.log(0.2), "VERB": math.log(0.5)},
    "VERB": {"DET": math.log(0.6), "NOUN": math.log(0.3), "VERB": math.log(0.1)},
}
EMISSION = {
    "DET": {"the": math.log(0.5), "a": math.log(0.4), "dog": math.log(0.05), "cat": math.log(0.03), "sees": math.log(0.02)},
    "NOUN": {"the": math.log(0.01), "a": math.log(0.01), "dog": math.log(0.4), "cat": math.log(0.38), "sees": math.log(0.2)},
    "VERB": {"the": math.log(0.01), "a": math.log(0.01), "dog": math.log(0.08), "cat": math.log(0.11), "sees": math.log(0.8)},
}


def viterbi(words):
    table = [{}]
    backpointers = [{}]
    for state in STATES:
        table[0][state] = START[state] + EMISSION[state].get(words[0], math.log(1e-6))
        backpointers[0][state] = None
    for index in range(1, len(words)):
        table.append({})
        backpointers.append({})
        for state in STATES:
            best_previous, best_score = None, float("-inf")
            for previous in STATES:
                score = table[index - 1][previous] + TRANSITION[previous][state]
                if score > best_score:
                    best_previous, best_score = previous, score
            table[index][state] = best_score + EMISSION[state].get(words[index], math.log(1e-6))
            backpointers[index][state] = best_previous
    last_state = max(table[-1], key=table[-1].get)
    path = [last_state]
    for index in range(len(words) - 1, 0, -1):
        path.append(backpointers[index][path[-1]])
    return list(reversed(path)), table


def main():
    path, table = viterbi(WORDS)
    for word, tag, scores in zip(WORDS, path, table):
        detail = ", ".join(f"{state}={scores[state]:.2f}" for state in STATES)
        print(f"{word:<6} -> {tag:<5} ({detail})")
    print("Tag sequence:", " ".join(path))
    return path


if __name__ == "__main__":
    main()
