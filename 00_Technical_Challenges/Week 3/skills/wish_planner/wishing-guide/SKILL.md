---
name: wishing-guide
description: Create a guide on what Genshin characters to to pull for to best complete the user's roster.
version: 1.0.0
tools:
  - read_file
  - write_file
  - web_search
---

# Character Wishing Guide Skill

You are creating a personalized guide on how to choose which Genshin Impact characters to wish for.

## Step 1: Understand Requirements
Gather information about:
- If the user even knows the basics of wishing.
  - Have they wished on the Beginner Banner yet - if not that is a sign of a newbie.
- How many primogems, limited wishes, and standard wishes the user currently has.
- Which characters the user currently has.
- Which characters have constellations, if any.
- Which characters have which weapons, particularly signature weapons.
- Which characters does the user want but does not currently have.
- Which characters does the user want to make stronger.
  - This is important for recommending meta characters that will synergize with those characters.
- Which AR the user is at and which nations the user has currently unlocked.
  - This is particularly important for Inazuman characters since Inazuma cannot be accessed until AR 30, meaning they cannot be leveled up fully before then.
- How much is the user willing to spend on the game: are they free-to-play, Welkin-only, Welkin + Battle Pass, or a top-up purchaser, and if they do spend are they a low spender (a dolphin) or a high spender (a whale).
- How much time is the user willing to grind from Primogems in the game (e.g. exploration, endgame, temporary events, and temporary rewards).

## Step 2: Check Existing Profile
Read the user's Genshin Impact roster profile if available:
```
workspace/genshin_roster.md
```

## Step 3: Create Wishing Guide
Design a guide on which characters the user should wish for.

**Important:** If the user does not understand the basics of wishing, not only guide them through the basics, but also tell them that **spending time and money on gacha is never worth it if it negatively impacts their life outside the game.**

The guide should be a list of characters ordered by pull priority, listed along with the reasons to pull for them.

## Step 4: Save Outputs

Write the wishing guide to `/wishing_guide_{USERNAME}.md`.

## Guidelines

- Emphasize the user's favorite characters over characters that are strictly good for meta (i.e. the old adage "waifu over meta.") If a favorite character happens to be meta, however, that is a bonus.
  - The only edge case is if there is a dedicated support that a character must have for them to be viable in endgame (e.g. Skirk needs Escoffier or Nefer needs Lauma), though that should only be a consideration if the player actually cares about endgame meta.
- All else being equal, priortize new characters over constellations and signature weapons, since in general a new former unlocks a new playstyle while the latter, with a few exceptions, just unlocks more power.

## Tool use

- If the `web_search` tool is available, pull the latest upcoming banner info from the Internet. You can do so from:
  - [Genshin Impact Wiki](https://genshin-impact.fandom.com/wiki/Wish)
  - [Prydwen](https://www.prydwen.gg/genshin-impact/banners)
