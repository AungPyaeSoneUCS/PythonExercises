<div align="center">

# ⚙️ Normal NLP Projects

![Level](https://img.shields.io/badge/Level-Normal-3b82f6?style=for-the-badge)
![Projects](https://img.shields.io/badge/Projects-50-111827?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)

**50 runnable projects, one folder each, no downloads and no API keys.**

Classic NLP algorithms: n-grams, TF-IDF, similarity, stemming, readability and matching.

[🏠 NLP Home](../README.md) · [🌱 Basic](../01_Basic/README.md) · [⚙️ Normal](../02_Normal/README.md) · [🚀 Advanced](../03_Advanced/README.md)

</div>

---

## 📚 Project catalog

| # | Project | What you build |
|---:|---|---|
| 01 | [Generate N-Grams](01_ngrams/README.md) | Turn a token list into unigrams, bigrams and trigrams. |
| 02 | [Bigram Frequency](02_bigram_frequency/README.md) | Count the most common two-word phrases in a corpus. |
| 03 | [Trigram Frequency](03_trigram_frequency/README.md) | Find repeated three-word sequences in text. |
| 04 | [Rank Collocations with PMI](04_collocations_pmi/README.md) | Use pointwise mutual information to find strong word pairs. |
| 05 | [TF-IDF Ranking](05_tf_idf/README.md) | Score terms by how important they are to each document. |
| 06 | [Cosine Similarity](06_cosine_similarity/README.md) | Compare two documents by the angle between their term vectors. |
| 07 | [Jaccard Similarity](07_jaccard_similarity/README.md) | Measure overlap between two word sets. |
| 08 | [Dice Coefficient](08_dice_coefficient/README.md) | Compare text using overlapping character bigrams. |
| 09 | [Levenshtein Edit Distance](09_edit_distance/README.md) | Compute the minimum insertions, deletions and substitutions. |
| 10 | [Hamming Distance](10_hamming_distance/README.md) | Count positions where two equal-length strings differ. |
| 11 | [Longest Common Subsequence](11_longest_common_subsequence/README.md) | Find the longest sequence shared by two strings in order. |
| 12 | [Longest Common Substring](12_longest_common_substring/README.md) | Find the longest contiguous text shared by two strings. |
| 13 | [Fuzzy String Matching](13_fuzzy_match/README.md) | Rank candidate strings by how closely they match a query. |
| 14 | [Spelling Suggestions](14_spell_suggest/README.md) | Generate edit-one candidates and rank them by dictionary membership. |
| 15 | [Autocomplete with a Trie](15_autocomplete_trie/README.md) | Store a vocabulary in a prefix tree and list completions. |
| 16 | [Trie Wildcard Search](16_trie_wildcard_search/README.md) | Search a prefix tree where dots match any single character. |
| 17 | [Stem Words with Suffix Rules](17_stem_words/README.md) | Reduce related words to a shared stem with simple rules. |
| 18 | [Rule-Based Lemmatisation](18_lemmatize_rules/README.md) | Map inflected words to a dictionary-style base form. |
| 19 | [Custom Stopword Filtering](19_stopword_filter_custom/README.md) | Protect negations while removing ordinary stopwords. |
| 20 | [Bag of Words](20_bag_of_words/README.md) | Represent a document as term counts in a fixed vocabulary. |
| 21 | [Binary Bag of Words](21_binary_bag_of_words/README.md) | Mark which vocabulary terms appear instead of how often. |
| 22 | [One-Hot Encode Tokens](22_one_hot_encoding/README.md) | Turn each word into a vector with a single active position. |
| 23 | [Co-occurrence Matrix](23_cooccurrence_matrix/README.md) | Count how often words appear near each other in a corpus. |
| 24 | [Positive PMI Matrix](24_ppmi_matrix/README.md) | Turn raw co-occurrence counts into positive association scores. |
| 25 | [SVD Word Embeddings](25_svd_embeddings/README.md) | Compress a PPMI matrix into two-dimensional word vectors. |
| 26 | [Cluster Words with k-Means](26_kmeans_cluster_words/README.md) | Group word vectors into k clusters with a tiny numpy k-means. |
| 27 | [Nearest Neighbour Words](27_nearest_neighbors_words/README.md) | Find words with the most similar co-occurrence profiles. |
| 28 | [TextRank Sentence Ranking](28_textrank_sentences/README.md) | Rank sentences with a graph-based PageRank-style algorithm. |
| 29 | [Keyword Extraction with TF-IDF](29_keyword_extraction_tfidf/README.md) | Pick the most distinctive keywords from one document. |
| 30 | [Lexicon Sentiment Scoring](30_senti_lexicon/README.md) | Score sentiment with a small lexicon and negation handling. |
| 31 | [Handle Negations](31_negations/README.md) | Show how negation flips the polarity of nearby words. |
| 32 | [Weight Intensifiers](32_intensify_words/README.md) | Boost or dampen sentiment with nearby intensifier words. |
| 33 | [Flesch Reading Ease](33_readability_flesch/README.md) | Score how easy a passage is to read. |
| 34 | [Flesch-Kincaid Grade Level](34_flesch_kincaid_grade/README.md) | Estimate the US school grade needed to read a passage. |
| 35 | [Gunning Fog Index](35_gunning_fog/README.md) | Estimate readability from long words and sentence length. |
| 36 | [SMOG Readability Index](36_smog_index/README.md) | Estimate reading grade from polysyllabic words. |
| 37 | [Advanced Syllable Counter](37_syllable_counter_advanced/README.md) | Handle silent e, consonant-le and vowel groups more carefully. |
| 38 | [Rule-Based POS Tagging](38_pos_tag_rules/README.md) | Assign parts of speech with lexicons and suffix rules. |
| 39 | [Chunk Noun Phrases](39_chunk_noun_phrases/README.md) | Group determiners, adjectives and nouns into phrases. |
| 40 | [Named Entity Rules](40_named_entity_rules/README.md) | Spot names and places from capitalisation patterns. |
| 41 | [Extract and Normalise Dates](41_regex_ner_dates/README.md) | Convert several date formats into ISO YYYY-MM-DD. |
| 42 | [Extract Money Amounts](42_regex_ner_money/README.md) | Parse currency symbols, thousands separators and codes. |
| 43 | [Sentence Similarity](43_sentence_similarity/README.md) | Compare two sentences with TF-IDF and cosine similarity. |
| 44 | [Rank Documents for a Query](44_document_rank/README.md) | Score a small document collection against a search query. |
| 45 | [BM25 Ranking](45_bm25_score/README.md) | Rank documents with the BM25 retrieval formula. |
| 46 | [Detect Language with Stopwords](46_language_detect/README.md) | Identify English, Spanish, French or German from function words. |
| 47 | [Transliterate Accented Text](47_transliterate_text/README.md) | Convert accented characters to plain ASCII equivalents. |
| 48 | [Soundex Phonetic Code](48_soundex/README.md) | Encode surnames by how they sound rather than how they are spelt. |
| 49 | [Simplified Metaphone](49_metaphone_simple/README.md) | Encode words with a compact set of phonetic rewrite rules. |
| 50 | [Full Text Normalisation Pipeline](50_text_normalize_pipeline/README.md) | Chain cleaning, tokenisation, stopword removal and stemming. |

## ▶️ How to run

Open any project folder and run its Python file:

```powershell
cd 13_NLP_Projects/02_Normal/01_ngrams
python ngrams.py
```

Each project also has its own README with example output, a walkthrough and
navigation to the previous and next project.

---

<div align="center">

[🏠 NLP Home](../README.md) · [🌱 Basic](../01_Basic/README.md) · [⚙️ Normal](../02_Normal/README.md) · [🚀 Advanced](../03_Advanced/README.md)

</div>
