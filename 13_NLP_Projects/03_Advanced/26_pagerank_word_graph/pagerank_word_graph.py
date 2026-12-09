"""Advanced 26 - PageRank on a Word Graph

Rank words by importance in a co-occurrence graph.

Run:
    python pagerank_word_graph.py
"""
import re
from collections import defaultdict

TEXT = (
    "natural language processing helps computers understand natural language. "
    "language models learn patterns from text and language data. "
    "text processing pipelines clean text before language models read it. "
    "computers use language models to answer questions about text."
)
WINDOW = 3
DAMPING = 0.85
ITERATIONS = 40


def build_graph(text, window=WINDOW):
    words = re.findall(r"[a-z]+", text.lower())
    graph = defaultdict(lambda: defaultdict(float))
    for index, word in enumerate(words):
        for offset in range(1, window + 1):
            for neighbour in (index - offset, index + offset):
                if 0 <= neighbour < len(words) and words[neighbour] != word:
                    graph[word][words[neighbour]] += 1.0
    return graph


def pagerank(graph, damping=DAMPING, iterations=ITERATIONS):
    nodes = list(graph)
    scores = {node: 1 / len(nodes) for node in nodes}
    for _ in range(iterations):
        updated = {node: (1 - damping) / len(nodes) for node in nodes}
        dangling = sum(scores[node] for node in nodes if not graph[node])
        for node in nodes:
            targets = graph[node]
            total = sum(targets.values())
            if not total:
                share = damping * scores[node] / len(nodes)
                for target in nodes:
                    updated[target] += share
                continue
            for target, weight in targets.items():
                updated[target] += damping * scores[node] * weight / total
        scores = updated
    return scores


def main():
    graph = build_graph(TEXT)
    scores = pagerank(graph)
    print("Nodes:", len(graph), " Edges:", sum(len(edges) for edges in graph.values()))
    for rank, (word, score) in enumerate(sorted(scores.items(), key=lambda item: item[1], reverse=True), 1):
        print(f"{rank:2d}. {word:<12} {score:.4f}")
    print("Top neighbours of 'language':", sorted(graph["language"].items(), key=lambda item: item[1], reverse=True)[:5])
    return scores


if __name__ == "__main__":
    main()
