"""Advanced 12 - Train an HMM with Baum-Welch

Estimate hidden Markov model parameters from observations only.

Run:
    python hmm_training_baum_welch.py
"""
import math

OBSERVATIONS = [0, 1, 0, 2, 1, 0, 2, 2, 1, 0, 1, 2]
STATES = [0, 1]
SYMBOLS = [0, 1, 2]
TRANSITION = [[0.6, 0.4], [0.3, 0.7]]
EMISSION = [[0.5, 0.3, 0.2], [0.1, 0.4, 0.5]]
PRIOR = [0.6, 0.4]


def forward_backward(observations):
    length = len(observations)
    alpha = [[0.0] * len(STATES) for _ in range(length)]
    beta = [[0.0] * len(STATES) for _ in range(length)]
    scale = [0.0] * length
    for state in STATES:
        alpha[0][state] = PRIOR[state] * EMISSION[state][observations[0]]
    scale[0] = sum(alpha[0]) or 1e-12
    alpha[0] = [value / scale[0] for value in alpha[0]]
    for t in range(1, length):
        for state in STATES:
            alpha[t][state] = sum(alpha[t - 1][prev] * TRANSITION[prev][state] for prev in STATES) * EMISSION[state][observations[t]]
        scale[t] = sum(alpha[t]) or 1e-12
        alpha[t] = [value / scale[t] for value in alpha[t]]
    for state in STATES:
        beta[-1][state] = 1.0
    for t in range(length - 2, -1, -1):
        for state in STATES:
            beta[t][state] = sum(TRANSITION[state][nxt] * EMISSION[nxt][observations[t + 1]] * beta[t + 1][nxt] for nxt in STATES) / scale[t + 1]
    gamma = [[alpha[t][state] * beta[t][state] for state in STATES] for t in range(length)]
    gamma = [[value / (sum(row) or 1e-12) for value in row] for row in gamma]
    xi = []
    for t in range(length - 1):
        matrix = []
        total = 0.0
        for i in STATES:
            row = []
            for j in STATES:
                value = alpha[t][i] * TRANSITION[i][j] * EMISSION[j][observations[t + 1]] * beta[t + 1][j]
                row.append(value)
                total += value
            matrix.append(row)
        xi.append([[value / (total or 1e-12) for value in row] for row in matrix])
    log_likelihood = sum(math.log(value) for value in scale)
    return gamma, xi, log_likelihood


def train(iterations=15):
    global TRANSITION, EMISSION, PRIOR
    history = []
    for _ in range(iterations):
        gamma, xi, log_likelihood = forward_backward(OBSERVATIONS)
        PRIOR = gamma[0][:]
        for i in STATES:
            denominator = sum(gamma[t][i] for t in range(len(OBSERVATIONS) - 1))
            for j in STATES:
                TRANSITION[i][j] = sum(xi[t][i][j] for t in range(len(OBSERVATIONS) - 1)) / (denominator or 1e-12)
        for i in STATES:
            denominator = sum(gamma[t][i] for t in range(len(OBSERVATIONS)))
            for symbol in SYMBOLS:
                numerator = sum(gamma[t][i] for t in range(len(OBSERVATIONS)) if OBSERVATIONS[t] == symbol)
                EMISSION[i][symbol] = numerator / (denominator or 1e-12)
        history.append(log_likelihood)
    return history


def main():
    history = train()
    for index, value in enumerate(history, 1):
        if index % 3 == 0 or index == 1:
            print(f"iteration {index:2d} log-likelihood={value:.4f}")
    print("Prior:", [round(value, 3) for value in PRIOR])
    print("Transition:")
    for row in TRANSITION:
        print("  ", [round(value, 3) for value in row])
    print("Emission:")
    for row in EMISSION:
        print("  ", [round(value, 3) for value in row])
    return history


if __name__ == "__main__":
    main()
