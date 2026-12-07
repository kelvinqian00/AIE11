# Decisions

One row, one decision. Week 1 was retrieval; Week 2 was the agent and its boundary;
this week is the **harness** - the engineering around the loop that lets it run a long,
multi-step job without drowning in its own context. By Week 5 this file explains the
decisions you made across the whole bootcamp.

## Harness, week 3

To keep with the Genshin Impact theme of my assignments, I decided to change the wellness coach into a Genshin Impact coach, to help both new and veteran players.

I tested two different scenarios: A completely new player (Sam) and a returning veteran player (Vanessa).

### New Player: Sam

| Pillar | Interaction | ✅/❌ | Notes |
| --- | --- | --- | --- |
| Planning | Start 30-day challenge: "I just started the game!" |❌ | The 30 day challenge is good enough just to learn game mechanics, but a more realistic version would explicitly track the story, particularly the Mondstadt Archon Quests. More concerning is that the **coordinator agent got stuck** trying to revise the plan to make it perfect, which made me force-quit the agent. For this reason, **all subsequent runs were made using Terra** as the coordinator model. |
| Memory | Try to restart after the agent crashed due to running out of API credits. | ❌ | Unsurprisingly, the agent had no recollection of Sam nor his progress. |
| Memory | Adapt to updates: "I got Noelle and Xingqiu on the Beginner's Wish." | ✅ | Recorded that perfectly (as evidenced by it being correctly retrieved in the Week 1 summary). |
| Memory | Count days: "How many days have it been since I started?" | ❌ | Failed to count the days successfully (it should have been at least 11, but it only counted 8). |
| Delegation | Incorrect delegation: "I got stuck in the Trails of Tianqiu quest." | ❌ | The agent was good in that it wrote a rescue plan file, but bad because it called the Character Builder subagent to do so. It would have been OK if it specifically helped with building Sam's characters for the fight, but it was tasked with being a "general combat specialist." (The coordinator also couldn't remember the details of the quest enemies, but at least it warned the user on that front.) |
| Delegation | Character build agent: "My characters are too underleveled." | ✅ | Delegated to the Character Builder subagent and retrieved a plausible sounding strategy. (I'm not sure if that strategy is actually viable but testing that is out of scope.) |
| Delegation | Which characters to get: "Should I get a free Xiangling or wish on the current banner to beat Trails of Tianqiu?" | ✅ | Delegated to the Wisher subagent and followed the wishing-guide skill to give the right recommendation. |
| Context Management | Week 1 check-in | ✅ | Decent enough summary that was written to a file and contained the most important facts of the runthrough. |
| Context Management | Observing the Context Extraction Assistant in the LangSmith traces | ❌ | It appears to run a lot (at least once, often a few times per chat), and the output doesn't seem to summarize that effectively IMO. |

### Returning Player: Vanessa

| Pillar | Interaction | ✅/⚠️/❌ | Notes |
| --- | --- | --- | --- |
| Planning | Start 30-day challenge: "I'm returning and my favorite characters are Raiden and Yelan, but I'm worried they're falling off, and I'm worried I'll need to wish because I'm F2P." | ⚠️ | It wrote a decent enough plan; however, it never called the Character Builder subagent to perform the character building. |
| Memory | `/new` then continue with where we left off. | ⚠️ | Surprisingly, recalled most of Vanessa's preferences, but her interest in Navia was not recorded as that was the last thing mentioned in the conversation. |
| Memory | Adapt to feedback: "I tried the Spiral Abyss and Raiden really is weak." | ✅ | Refrained from giving into powercreep and wishing just for meta, and instead wrote a diagnostic guide. |
| Delegation | Character build agent: "How to fix my failing Spiral Abyss teams." | ✅ | Delegated to the Character Builder Agent and gave sound advice within the constraints. |
| Delegation | Which characters to get: "Should I get Navia because I saw a cool cosplay, even if it means retiring from the Spiral Abyss for a while?" | ✅ | Gave a reasonable response telling Vanessa to save her primos, and called the Wisher subagent to do so. |
| Context Management | General summary | ✅ | The summary included all relevant details. |

**What I changed**

Tightening up the subagents by refining their and the coordinating agent's prompts and making the skills specific to them; I also did a bit of query-improving by using a different kind of corpus and narrowing the query to its structure.

Note: The new GenshinGuide.txt file I added was modified from the [genshin-guide](https://github.com/DwytMCL/genshin-guide) repo by DwytMCL.

**Why**

One of the biggest issues I was facing was both subagents and the corpus not being used. With the subagents, the coordinator would often (though not always) do the task the subagents were supposed to do.

With Claude Code's help, I was able to refine the subagents by a. removing the skills from the top-level agent and b. removing the delegation specifics from the top-level system prompt, since according to Claude they were pulling it away from the subagents' desire to do their tasks.

As for the corpus, I initially had a regular text-base corpus (specifically [this new player tutorial from Keqingmains](https://keqingmains.com/misc/newbie-guide/)), but it never got searched, since the model had enough knowledge of basic Genshin gameplay in its training data.

**What would change my mind**

I would undo it if after additional testing, we saw that the increased frequency of subagent delegation was just a mirage and that there was effectively no change. I would also consider changing it if it makes the coordinator worse (and I did notice that it stopped writing plan documents as often).

**Update:** In the Loom video, we see an example of that happening: the Character Builder subagent is _still_ being used as a general-purpose subagent. As such, we may need to consider alternate strategies (such as routing; see below) to ensure that subagents are used only when they are supposed to.

---

## Spawn vs. route: why a deep agent? (answer this one too)

**The call:** Session 6 showed two routes to the same idea - a **deep agent** that
*spawns* subagents (the library manages their context), and a LangGraph **team** with a
**supervisor** that *routes* to specialists (you wire every edge). You built the spawn
version.

> In two or three lines: for this 30-day coach, what did spawning buy you over an
> explicit routed team, and where - if anywhere - would the routed version have been the
> better call? (If you built the supervisor version as your augmentation, answer it the
> other way round.)

If I'm understanding correctly, routing to specialists is far more deterministic. Spawning subagents means that the coordinator would not need to spawn if there is no need for their functionality (e.g. if the user already has characters built and just wants to get through the quests).
