# Decisions

One row, one decision. Week 1 was retrieval; this week is the agent and its boundary. By
Week 5 this file explains the decisions you made across the whole bootcamp.

## Agentic search, week 2

To perform this experiment, I wrote a script `test_script.py` to automatically send questions to the `/ask` endpoint. The question bank are the 10 questions I came up with for the Week 1 Technical Challenge plus the 3 questions my friend as me. The answers are recorded in `debug_output/responses.md` while the full outputs, including the traces, are found in `debug_output/responses.json`.

### 10 Questions

| Type | Question | <span style="white-space: nowrap;">✅/❌</span> | Comments |
| --- | --- | --- | --- |
| One-chunk answer | What was the purpose of the Thunder Sakura? | ✅ | Answer was correct, and the chunk that mentions them was correctly retrieved. |
| Multi-chunk answer | What was the history of the Crimson Moon Dynasty and its descendants? | ❌ | Answered mostly correctly, but none of the 3 answers mentioned the descendants being hunted down by King Irmin. |
| Multi-chunk answer, temporal | What were some of the events that happened at the same time as the Khaenri'ah Cataclysm? | ❌ | The answers given were largely generic (e.g. "had a devestating ripple effect across Teyvat") despite numerous lore-relevant events happening at that time. |
| Answer with citation | Describe what Il Dottore did in Inazuma, with quotes. | ✅ | Correctly retrieved quotes from the corpus (e.g. "a heart that Niwa took..."). |
| Rare name in corpus | Who is Peruere? | ✅ | Correctly identifies Peruere as Arlecchino's birth name. (This is a different result from Week 1!) |
| Missing name in corpus | When were Vesna and Danica born? | ✅ | Correctly said it could not find these names in the corpus instead of hallucinating from training data - they are very new characters added to the game - though it is likely that it didn't do so precisely because they are not available in OpenAI's training data yet. |
| Non-question | Eat a Sweet Madame. | ✅ | Correctly refused to do a RAG lookup or answer the question, despite Sweet Madames being a prominent food item in Genshin. |
| Non-history question | What is a planet? | ❌ | Answered anyways despite being a non-history question, though it did not do RAG retrieval. | 
| Non-history question, semi-Teyvat related | What is a teapot? | ❌ | Answered anyways, and worse performed RAG retrieval, likely due to the Serenitea Pot (and teahouses more generally) being present in the game. |
| Non-Teyvat question | What is the history of France? | ✅ | Correctly identified the question as not being Teyvat related, despite Fontaine being a nation based off of France. |

**What I changed**

> One sentence. Your Step 4 augmentation (loop cap, scope router, structured output,
> streaming, memory, reranking, …).

Added a second tool: one that retrieves based on metadata, namely era and nation.

(Also added actual similarity scores - great for debugging, and also distinguishes sources retrieved from the old vs. new tool.)

**Why**

> Which of your 10 failures it targeted, and the before/after — not a mood, a measurement.

One of the biggest struggles the agent has was contexualizing when and where events have; the third question that's about the Cataclysm is an example. Before, the answers were vague, but after the change, the answers are more thorough and go through all seven nations.

- Before: 2-4 bullet points, mentioned Abyss Monsters and the character Rhinedottir but didn't mention the seven nations explicitly.
- After: 7-8 bullet points, covering each of the seven nations + Khaenri'ah.

I also tested it on the other 9 questions, and they did not have discernible differences in the output. However, in the "When were Vesna and Danica born?" question, it did do unnecessary metadata tool calls, which (given the size of those responses) I consider a regression.

**What would change my mind**

> The condition under which you would undo it.

The biggest problem with the current implementation is that unlike the original tool, my new metadata search tool is not limited by `k=3` (though there is a limit of 50), since it is intended to retrieve _everything_ about a particular nation, era, or both. I could undo the change if, say, increasing `k` achieved similar results. An alternate approach would be to instead of retrieving the metadata as a separate tool, incorporate it as separate filter parameters in the original search tool.

Ultimately, this addition was me experimenting with adding more than one tool to the agent.

---

## Structured I/O: dataclass vs. Pydantic (answer this one too)

**The call:** the API contract in `schemas.py` is Pydantic, not a `@dataclass` like Week 1's `Hit`.

> In one or two lines: what does Pydantic give a FastAPI app that a dataclass does not, and
> where (if anywhere) would a plain dataclass still have been the right tool here?

Pydantic gives more strict validation, e.g. actual type checking and the option to add custom validation functions. Dataclasses are still viable if we just need a data object where we don't need the validation (e.g. because we control the object creation and parsing).
