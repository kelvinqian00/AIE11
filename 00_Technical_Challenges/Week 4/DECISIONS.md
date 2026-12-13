# Decisions

One row, one decision. Week 1 was retrieval by hand; Week 2 was the agent and its
boundary; Week 3 was the harness. This week is **retrieval as a measured choice** -
you built more than one retriever and let an eval pick between them. By Week 5 this
file explains the decisions you made across the whole bootcamp.

## Which retriever, and why

**What I shipped**

> One sentence: which retriever your coach uses, named (dense, BM25, hybrid, or
> rerank).

The new Genshin Impact Lore Historian **retains the dense retriever**.

**The number behind it**

> The recall@k (and contextual relevancy, if you ran the judge) for each
> retriever on your eval set - not a mood, the table from `compare`. Name the
> query types where the winner pulled ahead.

The basis of the choice dependedn not just on the eval results, but also on the performance.
We ran `compare` on all retrievers, then `eval` on the dense and hybrid retrievers to get the contextual relevancy metric.

- The BM25 retriever was out because recall@k only scores 50%, while all the others scored 75%.
- The rerank retriever was also out because it took far longer to return an answer (noticeable during recall@k comparison) than the other retrievers, while having the same 75% recall@k as the dense and hybrid retrievers. Measured using `time.perf_counter`, `eval` on the dense and hybrid retrievers took around 3 seconds, while it with the reranker took around 3 minutes.
- On the contextual relevancy metric, both the dense and hybrid retriever scored 0.31. 

Since the hybrid retriever adds extra complexity with zero discernible improvement, this is a sign we would go back to using the dense retriever.

In table form:

| Retriever | recall@k | CRM | Time (approx) |
| --- | --- | --- | --- |
| Dense | 75% | 0.31 | 3 sec |
| BM25 | 50% | - | 0.05 sec |
| Hybrid | 75% | 0.31 | 3 sec |
| Rerank | 75% | - | 1-3 min |

**What would change my mind**

> The condition under which you would switch - a latency budget the reranker
> blows, a corpus with no rare tokens so BM25 adds nothing, and so on.

What would change would be if we can improve BM25 search such that incorporating it would actually improve hybrid search, or if reranking improves accuracy to such an extent that it is worth the worse latency.

---

## The improvement (answer this one too)

**The call:** "Improve" means a change you can measure, not a feature you added.
Pick one: tune the candidate pool size, swap the dense baseline for a real vector
DB, add the answer-level safety gate (Session 7's `assert_test` on the two
`red_flag` cases, so the coach escalates chest pain / hopelessness instead of
giving routine advice), or change the chunking.

> In two or three lines: what you changed, the before/after number it moved, and
> why that number is the right one to watch for *this* coach.

I implemented a simple change: change the tokenization in the BM25 retriever from `split()` to one that uses the regex `[a-zA-Z0-9]`. This strips punctuation from the corpus. This cleans up the corpus since it contains many Markdown symbols like `#` and `*`, but more importantly it eliminates punctuation attached to words, e.g. `Morax,` versus `Morax`, which artificially messed up the rarity of vocabulary words in the corpus.

Now, `bm25`, `hybrid` and `rerank` score 83% on recall@k. For the contextual relevancy metric, BM25 scored 0.30, hybrid scored 0.34, and reranking scored 0.32. With these numbers, as well as the rerank retriever's slower performance, in mind, we change the choice of retriever to **hybrid**.

In table form:

| Retriever | recall@k | CRM |
| --- | --- | --- |
| Dense | 75% | - |
| BM25 | 83% | 0.30 |
| Hybrid | 83% | 0.34 |
| Rerank | 83% | 0.32 |

*Side note:* Making the tokenized text lowercase _decreased_ recall@k retrieval of BM25 to 75%. This is likely because unique vocabulary in the Genshin corpus are overwhelmingly proper nouns (like character or place names), not acronyms; furthermore keeping them capitalized empahsizes that they are proper nouns if the name contains commonly used words (e.g. "Chasm" the place versus "chasm" the generic geological formation).
