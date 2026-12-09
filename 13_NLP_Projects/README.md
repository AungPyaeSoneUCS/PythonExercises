<div align="center">

# 🧠 NLP Projects

![Projects](https://img.shields.io/badge/Projects-150-111827?style=for-the-badge)
![Levels](https://img.shields.io/badge/Levels-3-6366f1?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Core-standard%20library-6b7280?style=for-the-badge)

**150 runnable natural language processing projects — 50 Basic, 50 Normal and 50 Advanced.**
Every project is a single folder with its own script and README, and every one runs
without downloads or API keys.

[🌱 Basic](01_Basic/README.md) · [⚙️ Normal](02_Normal/README.md) · [🚀 Advanced](03_Advanced/README.md) · [🏠 Home](../README.md)

</div>

---

## 🚀 Why this collection

- **Self-contained** — each folder holds one runnable Python file plus a README.
- **Progressive** — start with token counting and finish with topic models, attention and a Transformer block.
- **Dependency-light** — pure Python by default; a handful of projects (mostly Advanced) use NumPy, which is already enough to demonstrate embeddings and attention.
- **Learn by running** — every README includes real example output captured from an actual run.

## 📁 Layout

```text
13_NLP_Projects/
├── 01_Basic/       50 text fundamentals
├── 02_Normal/      50 classic NLP algorithms
└── 03_Advanced/    50 models and mini systems
```

## ▶️ Run any project

```powershell
cd 13_NLP_Projects/01_Basic/01_tokenize_words
python tokenize_words.py
```

Each level folder also has an index README, and each project README links back
to this page and to the previous and next project.

---

## 📚 Complete catalogue

### 🌱 Basic · 50 projects

Text fundamentals: tokens, counts, regex, cleaning and small string utilities.

| # | Project | What you build |
|---:|---|---|
| 01 | [Tokenize Words](01_Basic/01_tokenize_words/README.md) | Split a paragraph into clean word tokens with a regular expression. |
| 02 | [Sentence Tokenizer](01_Basic/02_sentence_tokenize/README.md) | Break a paragraph into sentences using punctuation boundaries. |
| 03 | [Lowercase and Normalise](01_Basic/03_lowercase_normalize/README.md) | Collapse whitespace and lowercase text into a canonical form. |
| 04 | [Remove Punctuation](01_Basic/04_remove_punctuation/README.md) | Strip punctuation characters while keeping the words readable. |
| 05 | [Remove Stopwords](01_Basic/05_remove_stopwords/README.md) | Filter out common words that carry little topical meaning. |
| 06 | [Character Frequency](01_Basic/06_char_frequency/README.md) | Count the most common letters in a piece of text. |
| 07 | [Word Frequency](01_Basic/07_word_frequency/README.md) | Count how often each word appears, ignoring case. |
| 08 | [Top N Words](01_Basic/08_top_words/README.md) | Rank a document's words and show the top five. |
| 09 | [Unique Words](01_Basic/09_unique_words/README.md) | List every distinct word in alphabetical order. |
| 10 | [Vocabulary Size and Diversity](01_Basic/10_vocabulary_size/README.md) | Measure vocabulary size and the type-token ratio. |
| 11 | [Average Word Length](01_Basic/11_average_word_length/README.md) | Compute the mean, shortest and longest word length. |
| 12 | [Longest Words](01_Basic/12_longest_words/README.md) | Find the longest distinct words in a document. |
| 13 | [Shortest Content Words](01_Basic/13_shortest_words/README.md) | List short words while skipping one- and two-letter noise. |
| 14 | [Count Vowels and Consonants](01_Basic/14_count_vowels_consonants/README.md) | Separate letters into vowels and consonants and count each group. |
| 15 | [Estimate Syllable Counts](01_Basic/15_count_syllables/README.md) | Estimate syllables per word with a vowel-group heuristic. |
| 16 | [Reverse Each Word](01_Basic/16_reverse_words/README.md) | Flip the letters inside every word while keeping word order. |
| 17 | [Reverse Sentence Order](01_Basic/17_reverse_sentence/README.md) | Put the words of a sentence into reverse order. |
| 18 | [Capitalise Sentences](01_Basic/18_capitalize_sentences/README.md) | Uppercase the first letter after every sentence boundary. |
| 19 | [Title Case Headlines](01_Basic/19_title_case/README.md) | Turn a sentence into headline-style title case. |
| 20 | [Convert to snake_case](01_Basic/20_snake_case/README.md) | Turn prose or camelCase into lower snake_case. |
| 21 | [Convert to camelCase](01_Basic/21_camel_case/README.md) | Build a lower camelCase identifier from a phrase. |
| 22 | [Convert to kebab-case](01_Basic/22_kebab_case/README.md) | Produce a URL-friendly kebab-case slug. |
| 23 | [Remove All Whitespace](01_Basic/23_remove_whitespace/README.md) | Delete spaces, tabs and newlines from a string. |
| 24 | [Collapse Repeated Spaces](01_Basic/24_collapse_spaces/README.md) | Replace runs of spaces with a single clean space. |
| 25 | [Extract Email Addresses](01_Basic/25_extract_emails/README.md) | Pull every email address out of a block of text. |
| 26 | [Extract URLs](01_Basic/26_extract_urls/README.md) | Find HTTP and HTTPS links inside free text. |
| 27 | [Extract Hashtags](01_Basic/27_extract_hashtags/README.md) | Collect hashtags from a social media style post. |
| 28 | [Extract Mentions](01_Basic/28_extract_mentions/README.md) | Find @mentions in a message and list them uniquely. |
| 29 | [Extract Numbers](01_Basic/29_extract_numbers/README.md) | Find integers and decimals in a paragraph. |
| 30 | [Extract Dates](01_Basic/30_extract_dates/README.md) | Recognise several common date formats in text. |
| 31 | [Find Phone Numbers](01_Basic/31_find_phone_numbers/README.md) | Detect phone numbers written with spaces, dashes or a prefix. |
| 32 | [Mask Email Addresses](01_Basic/32_mask_emails/README.md) | Redact email addresses before sharing text. |
| 33 | [Mask Phone Numbers](01_Basic/33_mask_phone_numbers/README.md) | Hide the middle digits of phone numbers. |
| 34 | [Word Length Histogram](01_Basic/34_word_length_histogram/README.md) | Show the distribution of word lengths as a text bar chart. |
| 35 | [Letter Frequency Ranking](01_Basic/35_letter_frequency/README.md) | Rank letters by frequency and show their share of the text. |
| 36 | [Words Starting With a Letter](01_Basic/36_starts_with_letter/README.md) | Filter a vocabulary to words that begin with a chosen letter. |
| 37 | [Words Ending With a Letter](01_Basic/37_ends_with_letter/README.md) | Find vocabulary items that end with a target letter. |
| 38 | [Words With a Prefix](01_Basic/38_words_with_prefix/README.md) | Search a text for words that share a given prefix. |
| 39 | [Words With a Suffix](01_Basic/39_words_with_suffix/README.md) | Find words that end with a chosen suffix. |
| 40 | [Find a Keyword](01_Basic/40_contains_keyword/README.md) | Check whether a keyword occurs and report its word positions. |
| 41 | [Replace a Whole Word](01_Basic/41_replace_word/README.md) | Replace a word without touching longer words that contain it. |
| 42 | [Remove Duplicate Words](01_Basic/42_remove_duplicate_words/README.md) | Keep the first occurrence of each word and drop repeats. |
| 43 | [Sort Words Alphabetically](01_Basic/43_sort_words/README.md) | Deduplicate a word list and sort it case-insensitively. |
| 44 | [Sort Words by Length](01_Basic/44_sort_words_by_length/README.md) | Order distinct words from shortest to longest. |
| 45 | [Build an Acronym](01_Basic/45_acronym_builder/README.md) | Create an acronym from the important words in a phrase. |
| 46 | [Extract Name Initials](01_Basic/46_initials/README.md) | Turn a full name into neatly spaced initials. |
| 47 | [Translate to Pig Latin](01_Basic/47_pig_latin/README.md) | Move a word's leading consonants to the end and add ay. |
| 48 | [Convert to Leetspeak](01_Basic/48_leetspeak/README.md) | Swap letters for digits to create a playful leetspeak style. |
| 49 | [Caesar Cipher](01_Basic/49_caesar_cipher/README.md) | Shift letters through the alphabet to encrypt and decrypt. |
| 50 | [Text Statistics Summary](01_Basic/50_text_stats_summary/README.md) | Report characters, words, sentences, vocabulary and averages. |

### ⚙️ Normal · 50 projects

Classic NLP algorithms: n-grams, TF-IDF, similarity, stemming, readability and matching.

| # | Project | What you build |
|---:|---|---|
| 01 | [Generate N-Grams](02_Normal/01_ngrams/README.md) | Turn a token list into unigrams, bigrams and trigrams. |
| 02 | [Bigram Frequency](02_Normal/02_bigram_frequency/README.md) | Count the most common two-word phrases in a corpus. |
| 03 | [Trigram Frequency](02_Normal/03_trigram_frequency/README.md) | Find repeated three-word sequences in text. |
| 04 | [Rank Collocations with PMI](02_Normal/04_collocations_pmi/README.md) | Use pointwise mutual information to find strong word pairs. |
| 05 | [TF-IDF Ranking](02_Normal/05_tf_idf/README.md) | Score terms by how important they are to each document. |
| 06 | [Cosine Similarity](02_Normal/06_cosine_similarity/README.md) | Compare two documents by the angle between their term vectors. |
| 07 | [Jaccard Similarity](02_Normal/07_jaccard_similarity/README.md) | Measure overlap between two word sets. |
| 08 | [Dice Coefficient](02_Normal/08_dice_coefficient/README.md) | Compare text using overlapping character bigrams. |
| 09 | [Levenshtein Edit Distance](02_Normal/09_edit_distance/README.md) | Compute the minimum insertions, deletions and substitutions. |
| 10 | [Hamming Distance](02_Normal/10_hamming_distance/README.md) | Count positions where two equal-length strings differ. |
| 11 | [Longest Common Subsequence](02_Normal/11_longest_common_subsequence/README.md) | Find the longest sequence shared by two strings in order. |
| 12 | [Longest Common Substring](02_Normal/12_longest_common_substring/README.md) | Find the longest contiguous text shared by two strings. |
| 13 | [Fuzzy String Matching](02_Normal/13_fuzzy_match/README.md) | Rank candidate strings by how closely they match a query. |
| 14 | [Spelling Suggestions](02_Normal/14_spell_suggest/README.md) | Generate edit-one candidates and rank them by dictionary membership. |
| 15 | [Autocomplete with a Trie](02_Normal/15_autocomplete_trie/README.md) | Store a vocabulary in a prefix tree and list completions. |
| 16 | [Trie Wildcard Search](02_Normal/16_trie_wildcard_search/README.md) | Search a prefix tree where dots match any single character. |
| 17 | [Stem Words with Suffix Rules](02_Normal/17_stem_words/README.md) | Reduce related words to a shared stem with simple rules. |
| 18 | [Rule-Based Lemmatisation](02_Normal/18_lemmatize_rules/README.md) | Map inflected words to a dictionary-style base form. |
| 19 | [Custom Stopword Filtering](02_Normal/19_stopword_filter_custom/README.md) | Protect negations while removing ordinary stopwords. |
| 20 | [Bag of Words](02_Normal/20_bag_of_words/README.md) | Represent a document as term counts in a fixed vocabulary. |
| 21 | [Binary Bag of Words](02_Normal/21_binary_bag_of_words/README.md) | Mark which vocabulary terms appear instead of how often. |
| 22 | [One-Hot Encode Tokens](02_Normal/22_one_hot_encoding/README.md) | Turn each word into a vector with a single active position. |
| 23 | [Co-occurrence Matrix](02_Normal/23_cooccurrence_matrix/README.md) | Count how often words appear near each other in a corpus. |
| 24 | [Positive PMI Matrix](02_Normal/24_ppmi_matrix/README.md) | Turn raw co-occurrence counts into positive association scores. |
| 25 | [SVD Word Embeddings](02_Normal/25_svd_embeddings/README.md) | Compress a PPMI matrix into two-dimensional word vectors. |
| 26 | [Cluster Words with k-Means](02_Normal/26_kmeans_cluster_words/README.md) | Group word vectors into k clusters with a tiny numpy k-means. |
| 27 | [Nearest Neighbour Words](02_Normal/27_nearest_neighbors_words/README.md) | Find words with the most similar co-occurrence profiles. |
| 28 | [TextRank Sentence Ranking](02_Normal/28_textrank_sentences/README.md) | Rank sentences with a graph-based PageRank-style algorithm. |
| 29 | [Keyword Extraction with TF-IDF](02_Normal/29_keyword_extraction_tfidf/README.md) | Pick the most distinctive keywords from one document. |
| 30 | [Lexicon Sentiment Scoring](02_Normal/30_senti_lexicon/README.md) | Score sentiment with a small lexicon and negation handling. |
| 31 | [Handle Negations](02_Normal/31_negations/README.md) | Show how negation flips the polarity of nearby words. |
| 32 | [Weight Intensifiers](02_Normal/32_intensify_words/README.md) | Boost or dampen sentiment with nearby intensifier words. |
| 33 | [Flesch Reading Ease](02_Normal/33_readability_flesch/README.md) | Score how easy a passage is to read. |
| 34 | [Flesch-Kincaid Grade Level](02_Normal/34_flesch_kincaid_grade/README.md) | Estimate the US school grade needed to read a passage. |
| 35 | [Gunning Fog Index](02_Normal/35_gunning_fog/README.md) | Estimate readability from long words and sentence length. |
| 36 | [SMOG Readability Index](02_Normal/36_smog_index/README.md) | Estimate reading grade from polysyllabic words. |
| 37 | [Advanced Syllable Counter](02_Normal/37_syllable_counter_advanced/README.md) | Handle silent e, consonant-le and vowel groups more carefully. |
| 38 | [Rule-Based POS Tagging](02_Normal/38_pos_tag_rules/README.md) | Assign parts of speech with lexicons and suffix rules. |
| 39 | [Chunk Noun Phrases](02_Normal/39_chunk_noun_phrases/README.md) | Group determiners, adjectives and nouns into phrases. |
| 40 | [Named Entity Rules](02_Normal/40_named_entity_rules/README.md) | Spot names and places from capitalisation patterns. |
| 41 | [Extract and Normalise Dates](02_Normal/41_regex_ner_dates/README.md) | Convert several date formats into ISO YYYY-MM-DD. |
| 42 | [Extract Money Amounts](02_Normal/42_regex_ner_money/README.md) | Parse currency symbols, thousands separators and codes. |
| 43 | [Sentence Similarity](02_Normal/43_sentence_similarity/README.md) | Compare two sentences with TF-IDF and cosine similarity. |
| 44 | [Rank Documents for a Query](02_Normal/44_document_rank/README.md) | Score a small document collection against a search query. |
| 45 | [BM25 Ranking](02_Normal/45_bm25_score/README.md) | Rank documents with the BM25 retrieval formula. |
| 46 | [Detect Language with Stopwords](02_Normal/46_language_detect/README.md) | Identify English, Spanish, French or German from function words. |
| 47 | [Transliterate Accented Text](02_Normal/47_transliterate_text/README.md) | Convert accented characters to plain ASCII equivalents. |
| 48 | [Soundex Phonetic Code](02_Normal/48_soundex/README.md) | Encode surnames by how they sound rather than how they are spelt. |
| 49 | [Simplified Metaphone](02_Normal/49_metaphone_simple/README.md) | Encode words with a compact set of phonetic rewrite rules. |
| 50 | [Full Text Normalisation Pipeline](02_Normal/50_text_normalize_pipeline/README.md) | Chain cleaning, tokenisation, stopword removal and stemming. |

### 🚀 Advanced · 50 projects

Models and pipelines: classifiers, sequence models, embeddings, topic models and mini apps.

| # | Project | What you build |
|---:|---|---|
| 01 | [Naive Bayes Text Classifier](03_Advanced/01_naive_bayes_classifier/README.md) | Train a multinomial Naive Bayes model on labelled sentences. |
| 02 | [Logistic Regression Classifier](03_Advanced/02_logistic_regression_classifier/README.md) | Train a logistic regression sentiment model with gradient descent. |
| 03 | [Perceptron Text Classifier](03_Advanced/03_perceptron_classifier/README.md) | Implement the classic mistake-driven perceptron for text. |
| 04 | [k-Nearest Neighbour Classifier](03_Advanced/04_knn_text_classifier/README.md) | Classify text by the labels of its nearest vector neighbours. |
| 05 | [Decision Tree Text Classifier](03_Advanced/05_decision_tree_classifier/README.md) | Grow a small decision tree using information gain. |
| 06 | [Spam Detector](03_Advanced/06_spam_detector/README.md) | Build a Naive Bayes spam filter and evaluate precision and recall. |
| 07 | [Trained Sentiment Classifier](03_Advanced/07_sentiment_classifier/README.md) | Train a sentiment model and inspect its class probabilities. |
| 08 | [Bigram Language Model](03_Advanced/08_bigram_language_model/README.md) | Train a smoothed bigram model and score sentences. |
| 09 | [Trigram Model with Backoff](03_Advanced/09_trigram_backoff_model/README.md) | Score text with a trigram model that backs off to shorter contexts. |
| 10 | [Markov Chain Text Generator](03_Advanced/10_markov_text_generator/README.md) | Generate new sentences from an order-two Markov chain. |
| 11 | [HMM Part-of-Speech Tagger](03_Advanced/11_hmm_pos_tagger/README.md) | Decode the best tag sequence with the Viterbi algorithm. |
| 12 | [Train an HMM with Baum-Welch](03_Advanced/12_hmm_training_baum_welch/README.md) | Estimate hidden Markov model parameters from observations only. |
| 13 | [Structured Perceptron Tagger](03_Advanced/13_structured_perceptron_tagger/README.md) | Train a sequence labeller with the structured perceptron. |
| 14 | [Beam Search Decoder](03_Advanced/14_beam_search_decoder/README.md) | Decode the highest scoring sequence with beam search. |
| 15 | [Skip-Gram Word Embeddings](03_Advanced/15_skipgram_embeddings/README.md) | Train word vectors with a NumPy skip-gram model. |
| 16 | [GloVe-Style Embeddings](03_Advanced/16_glove_style_embeddings/README.md) | Build dense vectors from weighted log co-occurrence counts. |
| 17 | [Subword Character Embeddings](03_Advanced/17_subword_embeddings/README.md) | Represent words by hashing their character n-grams. |
| 18 | [Document Embeddings](03_Advanced/18_doc_embeddings/README.md) | Average word vectors into a vector for each document. |
| 19 | [SIF Sentence Embeddings](03_Advanced/19_sentence_embeddings_sif/README.md) | Weight word vectors by frequency and remove the top principal component. |
| 20 | [LDA Topic Model](03_Advanced/20_lda_topic_model/README.md) | Discover latent topics with collapsed Gibbs sampling. |
| 21 | [NMF Topic Model](03_Advanced/21_nmf_topic_model/README.md) | Factorise a TF-IDF matrix to reveal topic words. |
| 22 | [PLSA Topic Model](03_Advanced/22_plsa_topic_model/README.md) | Estimate topics with expectation maximisation. |
| 23 | [Agglomerative Word Clustering](03_Advanced/23_agglomerative_clustering/README.md) | Merge the closest word clusters with average linkage. |
| 24 | [DBSCAN Word Clustering](03_Advanced/24_dbscan_words/README.md) | Cluster word vectors by density and label outliers as noise. |
| 25 | [Spectral Clustering](03_Advanced/25_spectral_clustering/README.md) | Cluster words using the eigenvectors of a similarity graph. |
| 26 | [PageRank on a Word Graph](03_Advanced/26_pagerank_word_graph/README.md) | Rank words by importance in a co-occurrence graph. |
| 27 | [Label Propagation](03_Advanced/27_label_propagation/README.md) | Spread labels through a similarity graph of documents. |
| 28 | [Active Learning Simulation](03_Advanced/28_active_learning/README.md) | Choose the most uncertain examples to label next. |
| 29 | [Noisy Channel Spell Corrector](03_Advanced/29_noisy_channel_speller/README.md) | Rank spelling candidates by language and error probability. |
| 30 | [Needleman-Wunsch Alignment](03_Advanced/30_needleman_wunsch/README.md) | Align two strings globally with dynamic programming. |
| 31 | [Smith-Waterman Local Alignment](03_Advanced/31_smith_waterman/README.md) | Find the best matching local region between two strings. |
| 32 | [Byte Pair Encoding Tokenizer](03_Advanced/32_bpe_tokenizer/README.md) | Learn subword merges from a corpus and tokenise with them. |
| 33 | [WordPiece Tokenizer](03_Advanced/33_wordpiece_tokenizer/README.md) | Segment words greedily using a subword vocabulary. |
| 34 | [Unigram Tokenizer](03_Advanced/34_unigram_tokenizer/README.md) | Segment words with the Viterbi algorithm over a unigram vocabulary. |
| 35 | [TF-IDF Vectorizer Class](03_Advanced/35_tfidf_vectorizer_class/README.md) | Build a reusable fit-transform vectorizer from scratch. |
| 36 | [Composable NLP Pipeline](03_Advanced/36_nlp_pipeline_class/README.md) | Chain text processing steps behind one fit-transform interface. |
| 37 | [Grid Search with Cross-Validation](03_Advanced/37_grid_search_cv/README.md) | Search smoothing values with k-fold cross-validation. |
| 38 | [k-Fold Cross-Validation](03_Advanced/38_cross_validation/README.md) | Evaluate a text classifier across several train-test splits. |
| 39 | [Classification Metrics Toolkit](03_Advanced/39_classification_metrics/README.md) | Compute a confusion matrix, precision, recall and F1. |
| 40 | [ROC Curve and AUC](03_Advanced/40_roc_auc/README.md) | Evaluate a scorer across every threshold with ROC and AUC. |
| 41 | [Text Augmentation](03_Advanced/41_text_augmentation/README.md) | Create training variants with synonym replacement and edits. |
| 42 | [Perplexity Evaluation](03_Advanced/42_perplexity_evaluation/README.md) | Compare unigram and bigram language models on held-out text. |
| 43 | [MMR Extractive Summarizer](03_Advanced/43_mmr_summarizer/README.md) | Select summary sentences with maximal marginal relevance. |
| 44 | [Template-Based Summarizer](03_Advanced/44_template_summarizer/README.md) | Generate a short abstractive-style summary from keywords. |
| 45 | [Retrieval Question Answering](03_Advanced/45_retrieval_qa/README.md) | Answer questions by retrieving the most relevant fact sentence. |
| 46 | [Semantic Search with LSA](03_Advanced/46_semantic_search/README.md) | Search documents in a reduced latent semantic space. |
| 47 | [Intent Classification Chatbot](03_Advanced/47_intent_chatbot/README.md) | Classify user messages into intents and reply with templates. |
| 48 | [Phrase-Based Dictionary Translator](03_Advanced/48_phrase_translator/README.md) | Translate short English phrases with greedy longest matching. |
| 49 | [Scaled Dot-Product Attention](03_Advanced/49_attention_numpy/README.md) | Implement attention with NumPy and inspect the weight matrix. |
| 50 | [Transformer Encoder Block](03_Advanced/50_transformer_encoder_numpy/README.md) | Build a mini encoder block with attention, FFN and layer norm. |

---

<div align="center">

[🌱 Basic](01_Basic/README.md) · [⚙️ Normal](02_Normal/README.md) · [🚀 Advanced](03_Advanced/README.md) · [🏠 Repo home](../README.md)

</div>
