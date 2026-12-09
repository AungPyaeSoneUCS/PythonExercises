<div align="center">

# 🚀 Advanced NLP Projects

![Level](https://img.shields.io/badge/Level-Advanced-a855f7?style=for-the-badge)
![Projects](https://img.shields.io/badge/Projects-50-111827?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)

**50 runnable projects, one folder each, no downloads and no API keys.**

Models and pipelines: classifiers, sequence models, embeddings, topic models and mini apps.

[🏠 NLP Home](../README.md) · [🌱 Basic](../01_Basic/README.md) · [⚙️ Normal](../02_Normal/README.md) · [🚀 Advanced](../03_Advanced/README.md)

</div>

---

## 📚 Project catalog

| # | Project | What you build |
|---:|---|---|
| 01 | [Naive Bayes Text Classifier](01_naive_bayes_classifier/README.md) | Train a multinomial Naive Bayes model on labelled sentences. |
| 02 | [Logistic Regression Classifier](02_logistic_regression_classifier/README.md) | Train a logistic regression sentiment model with gradient descent. |
| 03 | [Perceptron Text Classifier](03_perceptron_classifier/README.md) | Implement the classic mistake-driven perceptron for text. |
| 04 | [k-Nearest Neighbour Classifier](04_knn_text_classifier/README.md) | Classify text by the labels of its nearest vector neighbours. |
| 05 | [Decision Tree Text Classifier](05_decision_tree_classifier/README.md) | Grow a small decision tree using information gain. |
| 06 | [Spam Detector](06_spam_detector/README.md) | Build a Naive Bayes spam filter and evaluate precision and recall. |
| 07 | [Trained Sentiment Classifier](07_sentiment_classifier/README.md) | Train a sentiment model and inspect its class probabilities. |
| 08 | [Bigram Language Model](08_bigram_language_model/README.md) | Train a smoothed bigram model and score sentences. |
| 09 | [Trigram Model with Backoff](09_trigram_backoff_model/README.md) | Score text with a trigram model that backs off to shorter contexts. |
| 10 | [Markov Chain Text Generator](10_markov_text_generator/README.md) | Generate new sentences from an order-two Markov chain. |
| 11 | [HMM Part-of-Speech Tagger](11_hmm_pos_tagger/README.md) | Decode the best tag sequence with the Viterbi algorithm. |
| 12 | [Train an HMM with Baum-Welch](12_hmm_training_baum_welch/README.md) | Estimate hidden Markov model parameters from observations only. |
| 13 | [Structured Perceptron Tagger](13_structured_perceptron_tagger/README.md) | Train a sequence labeller with the structured perceptron. |
| 14 | [Beam Search Decoder](14_beam_search_decoder/README.md) | Decode the highest scoring sequence with beam search. |
| 15 | [Skip-Gram Word Embeddings](15_skipgram_embeddings/README.md) | Train word vectors with a NumPy skip-gram model. |
| 16 | [GloVe-Style Embeddings](16_glove_style_embeddings/README.md) | Build dense vectors from weighted log co-occurrence counts. |
| 17 | [Subword Character Embeddings](17_subword_embeddings/README.md) | Represent words by hashing their character n-grams. |
| 18 | [Document Embeddings](18_doc_embeddings/README.md) | Average word vectors into a vector for each document. |
| 19 | [SIF Sentence Embeddings](19_sentence_embeddings_sif/README.md) | Weight word vectors by frequency and remove the top principal component. |
| 20 | [LDA Topic Model](20_lda_topic_model/README.md) | Discover latent topics with collapsed Gibbs sampling. |
| 21 | [NMF Topic Model](21_nmf_topic_model/README.md) | Factorise a TF-IDF matrix to reveal topic words. |
| 22 | [PLSA Topic Model](22_plsa_topic_model/README.md) | Estimate topics with expectation maximisation. |
| 23 | [Agglomerative Word Clustering](23_agglomerative_clustering/README.md) | Merge the closest word clusters with average linkage. |
| 24 | [DBSCAN Word Clustering](24_dbscan_words/README.md) | Cluster word vectors by density and label outliers as noise. |
| 25 | [Spectral Clustering](25_spectral_clustering/README.md) | Cluster words using the eigenvectors of a similarity graph. |
| 26 | [PageRank on a Word Graph](26_pagerank_word_graph/README.md) | Rank words by importance in a co-occurrence graph. |
| 27 | [Label Propagation](27_label_propagation/README.md) | Spread labels through a similarity graph of documents. |
| 28 | [Active Learning Simulation](28_active_learning/README.md) | Choose the most uncertain examples to label next. |
| 29 | [Noisy Channel Spell Corrector](29_noisy_channel_speller/README.md) | Rank spelling candidates by language and error probability. |
| 30 | [Needleman-Wunsch Alignment](30_needleman_wunsch/README.md) | Align two strings globally with dynamic programming. |
| 31 | [Smith-Waterman Local Alignment](31_smith_waterman/README.md) | Find the best matching local region between two strings. |
| 32 | [Byte Pair Encoding Tokenizer](32_bpe_tokenizer/README.md) | Learn subword merges from a corpus and tokenise with them. |
| 33 | [WordPiece Tokenizer](33_wordpiece_tokenizer/README.md) | Segment words greedily using a subword vocabulary. |
| 34 | [Unigram Tokenizer](34_unigram_tokenizer/README.md) | Segment words with the Viterbi algorithm over a unigram vocabulary. |
| 35 | [TF-IDF Vectorizer Class](35_tfidf_vectorizer_class/README.md) | Build a reusable fit-transform vectorizer from scratch. |
| 36 | [Composable NLP Pipeline](36_nlp_pipeline_class/README.md) | Chain text processing steps behind one fit-transform interface. |
| 37 | [Grid Search with Cross-Validation](37_grid_search_cv/README.md) | Search smoothing values with k-fold cross-validation. |
| 38 | [k-Fold Cross-Validation](38_cross_validation/README.md) | Evaluate a text classifier across several train-test splits. |
| 39 | [Classification Metrics Toolkit](39_classification_metrics/README.md) | Compute a confusion matrix, precision, recall and F1. |
| 40 | [ROC Curve and AUC](40_roc_auc/README.md) | Evaluate a scorer across every threshold with ROC and AUC. |
| 41 | [Text Augmentation](41_text_augmentation/README.md) | Create training variants with synonym replacement and edits. |
| 42 | [Perplexity Evaluation](42_perplexity_evaluation/README.md) | Compare unigram and bigram language models on held-out text. |
| 43 | [MMR Extractive Summarizer](43_mmr_summarizer/README.md) | Select summary sentences with maximal marginal relevance. |
| 44 | [Template-Based Summarizer](44_template_summarizer/README.md) | Generate a short abstractive-style summary from keywords. |
| 45 | [Retrieval Question Answering](45_retrieval_qa/README.md) | Answer questions by retrieving the most relevant fact sentence. |
| 46 | [Semantic Search with LSA](46_semantic_search/README.md) | Search documents in a reduced latent semantic space. |
| 47 | [Intent Classification Chatbot](47_intent_chatbot/README.md) | Classify user messages into intents and reply with templates. |
| 48 | [Phrase-Based Dictionary Translator](48_phrase_translator/README.md) | Translate short English phrases with greedy longest matching. |
| 49 | [Scaled Dot-Product Attention](49_attention_numpy/README.md) | Implement attention with NumPy and inspect the weight matrix. |
| 50 | [Transformer Encoder Block](50_transformer_encoder_numpy/README.md) | Build a mini encoder block with attention, FFN and layer norm. |

## ▶️ How to run

Open any project folder and run its Python file:

```powershell
cd 13_NLP_Projects/03_Advanced/01_naive_bayes_classifier
python naive_bayes_classifier.py
```

Each project also has its own README with example output, a walkthrough and
navigation to the previous and next project.

---

<div align="center">

[🏠 NLP Home](../README.md) · [🌱 Basic](../01_Basic/README.md) · [⚙️ Normal](../02_Normal/README.md) · [🚀 Advanced](../03_Advanced/README.md)

</div>
