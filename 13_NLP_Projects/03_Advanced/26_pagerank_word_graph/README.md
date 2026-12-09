<div align="center">

# PageRank on a Word Graph

![Level](https://img.shields.io/badge/Level-Advanced-a855f7?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 26 of 50 · Advanced**

Rank words by importance in a co-occurrence graph.

[🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [← Previous](../25_spectral_clustering/README.md) · [Next →](../27_label_propagation/README.md)

</div>

---

## ✨ What it does

PageRank treats words as nodes and co-occurrences as links. Words that are linked from other important words receive higher scores.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/03_Advanced/26_pagerank_word_graph
python pagerank_word_graph.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Nodes: 23  Edges: 162
 1. language     0.1416
 2. text         0.0981
 3. models       0.0830
 4. computers    0.0556
 5. processing   0.0519
 6. natural      0.0426
 7. to           0.0337
 8. answer       0.0332
 9. pipelines    0.0318
10. use          0.0317
11. and          0.0316
12. before       0.0316
13. read         0.0315
14. patterns     0.0315
15. from         0.0315
16. data         0.0312
17. clean        0.0312
18. it           0.0309
19. learn        0.0308
20. helps        0.0306
21. understand   0.0304
22. questions    0.0292
23. about        0.0249
Top neighbours of 'language': [('models', 4.0), ('natural', 3.0), ('computers', 3.0), ('text', 3.0), ('processing', 2.0)]
```

## 🔍 How it works

1. Build a weighted graph of neighbouring words.
2. Normalise outgoing weights and initialise uniform scores.
3. Iterate the PageRank update and print the top words.

## 🧩 Key concepts

- **PageRank**
- **Graphs**
- **Power iteration**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../25_spectral_clustering/README.md) · [🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [Next →](../27_label_propagation/README.md)

</div>
