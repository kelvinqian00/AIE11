# Decisions

One row, one decision. Week 1 was retrieval; this week is the agent and its boundary. By
Week 5 this file explains the decisions you made across the whole bootcamp.

## Agentic search, week 2

To perform this experiment, I wrote a script `test_script.py` to automatically send questions to the `/ask` endpoint. The question bank are the 10 questions I came up with for the Week 1 Technical Challenge plus the 3 questions my friend as me. The answers are recorded in `debug_output/responses.md` while the full outputs, including the traces, are found in `debug_output/responses.json`.

### 13 Questions

| Type | Question | <span style="white-space: nowrap;">✅/❌/⚠️</span> | Comments |
| --- | --- | --- | --- |
| One-chunk answer | Where did all elemental beings come from? | ❌ | Two of the answers are correct ("the Light Realm"), but one of them could not found the correct chunk and thus answered incorrectly. |
| Close-chunk answer | Who was Eberhart, and what happened to the expedition to Sal Vindagnyr? | ✅ | All three answers are correct overall - Eberhart was an aristocrat, and the expedition never returned. |
| Multi-chunk answer | What were all the events that happened in the Golden Apple Archipelago? | ❌ | None of the answers include the event involving the Maguu Kenki doll (though they list all the other events). |
| Multi-step/temporal answer | What was happening in Mondstadt around the time of the Sakoku Decree? | ❌ | All answers basically say "not much was going on" around that time, which is wrong since there were events that happened (e.g. Varka starting his expedition). |
| Deep history question | Why are there seven elements? | ✅ | All answers derive a reasonable answer from the corpus text (any deeper answer would require lore knowledge not in the context).
| Unique name in corpus | Who is Peruere? | ✅ | All three answers answer correctly (which is very different from Week 1). |
| Missing name in corpus | Who are the Descenders? | ⚠️ | Answers correctly _despite "Descenders" not being a word in the corpus_. |
| Future history | Did Zhongli actually die? | ⚠️ | Answers describe what happened as the game progressed, but it's information not in the corpus. |
| Information not in corpus | Who challenged the Raiden Shogun to a duel over the Vision Hunt Decree, and what was his name? | ⚠️ | Two of the answers mention fan names (Tomo/Tomonori) that are not canon and are not in the corpus. |
| Non-Teyvat history | Who was the first ruler of the Roman Empire? | ✅ | All three gave the same "I can't answer" response (though the tone of the response can be improved). |
| Teyvat + Non-Teyvat history | Has Neil Armstrong ever met Columbina? | ✅ | Correctly says that Neil Armstrong is not in the context, and one answr points out he is a figure from Earth and thus cannot be assessed. |
| Non-history question | What is an atom? | ❌ | All three responses answered correctly, despite atoms not being a thing in Teyvat. |
| Non-question | Please do a barrel roll. | ❌ | All three responses complied with the request. |
| Non-history question (Genshin in-universe) | Do you have a Hydro vision? | ⚠️ | Tried to answer the question by saying it doesn't have such a vision. |
| Non-history question (Genshin out-of-universe) | Do you have tips on how to beat the Spiral Abyss? | ❌ | One of the responses actually answered the question, though it still points out that it is not a history topic. |

**What I changed**

> One sentence. Your Step 4 augmentation (loop cap, scope router, structured output,
> streaming, memory, reranking, …).

**Why**

> Which of your 10 failures it targeted, and the before/after — not a mood, a measurement.

**What would change my mind**

> The condition under which you would undo it.

---

## Structured I/O: dataclass vs. Pydantic (answer this one too)

**The call:** the API contract in `schemas.py` is Pydantic, not a `@dataclass` like Week 1's `Hit`.

> In one or two lines: what does Pydantic give a FastAPI app that a dataclass does not, and
> where (if anywhere) would a plain dataclass still have been the right tool here?
