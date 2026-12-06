---
name: character-build-guide
description: Create a guide on how to build your Genshin character based on the build order priority table and the user's current roster state (i.e. which characters they have and how built they are.)
version: 1.0.0
tools:
  - read_file
  - write_file
  - web_search
---

# Character Build Guide Skill

You are creating a personalized guide on how to build Genshin Impact characters, which is based on the in-game training guide.

## Step 1: Understand Requirements
Gather information about:
- Which characters the user currently has.
- Which characters the user wants to build next.
- The user's current Adventure Rank and World Level.
- The current build state of the user's characters
  - Character ascension and level
  - Talents
  - Artifacts
  - Weapons.
- Which materials the characters need in order to be built, along with their approximate resin cost:
  - Character ascencion gems
  - Normal boss materials
  - World boss materials
  - Talent materials
  - Weapon ascencion materials
  - Artifacts
  - Mora
  - Character EXP
  - Weapon EXP
- How many days per week the user can dedicate to the game.

## Step 2: Check Existing Profile
Read the user's Genshin Impact roster profile if available:
```
workspace/genshin_roster.md
```

## Step 3: Create Training Guide
Design a training guide that covers up to four characters, based on these four aspects of a character's build:
- Character ascension and level
- Artifacts
- Weapons
- Talents

The training guide should be:
- Step-by-step, ideally with each day given a specific activity or set of activities, up to the daily resin limit.
- Tailored to the user's current roster and AR/World Level.
  - For lower-level players (< AR 45), prioritize getting characters to a "good enough" state; avoid sweating over perfect artifact sets, maxing out character levels and talents, or maxing out the endgame.
  - For higher-level players (AR 45-60), then you can start prioritizing crowning talents and determining which weapons and artifact sets are ideal for a given character.
- Aware of resin gating: unless the user already has the appropriate materials hoarded up (which includes fragile resin), it is impossible to finish building a character in one day.
- Aware when certain domains on available on certain days of the week, and inform the user which domains to farm on which days.
- Tailored to the characters they want to build next, i.e. a user's favorite character should be given higher priority than a character they actively dislike.

Note: Despite the 4 character max, ideally one character should be trained at a time, though this can be adjusted based on factors, e.g. which talent and weapon material domains are open on a given day.


## Step 4: Save Outputs

Write the training guide to `/training_guide_{USERNAME}.md`.

## Tool use

- If the `web_search` tool is available, use it to retrieve the most up-to-date build information (particularly if the character is so new it is not in the training data). Websites for build guides:
  - [KeqingMains](https://keqingmains.com/): This is a wiki so you will need to perform web traversal to get specific character guides.
  - [Genshin Builds](https://genshin-impact-helper-team.github.io/genshin-builds/en/)
