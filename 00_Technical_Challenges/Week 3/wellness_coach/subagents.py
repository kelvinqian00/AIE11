"""Pillar ③ - Delegation: specialists the coordinator can spawn.  ✏️ YOURS TO WRITE.

A single agent with "exercise + nutrition + sleep + research" crammed into one
prompt gets muddled and its context fills with everyone's tool output. The Deep
Agents answer (Task 7, Task 12) is **subagents**: the coordinator hands a sub-job
to a specialist that runs in its *own fresh context window* via the built-in
``task`` tool, and only the specialist's answer comes back - not its scratch work.

A subagent is just a dict. You return a list of them.

Reference: Deep Agents notebook, Task 7 (``research_subagent`` / ``writing_subagent``)
and Task 12 (the ``specialist(...)`` helper building three domain experts).
"""

from __future__ import annotations

from langchain_openai import ChatOpenAI

from pathlib import Path

WISH_SKILL = str((Path(__file__).parent.parent / "skills/wish_planner").absolute())
BUILD_SKILL = str((Path(__file__).parent.parent / "skills/character_builder").absolute())


def build_specialists(worker: ChatOpenAI, tools: list | None = None) -> list[dict]:
    """Return **at least two** specialist subagent definitions.

    Each specialist is a dict with these keys:

        - ``name``:         short identifier the coordinator delegates to.
        - ``description``:  one line - *when* the coordinator should pick this one
                            (the coordinator routes on this, so make it crisp).
        - ``system_prompt``: the specialist's focused instructions, including
                            Sam's constraints (bad knee → no high-impact;
                            peanut allergy → no peanuts).
        - ``model``:        the ``worker`` model (cheap, context-isolated).
        - ``tools``:        (optional) tools this specialist may use, e.g. web
                            search or the guide tool from ``tools``.

    Args:
        worker: the cheap model to staff specialists with.
        tools: shared tools (guide search, web search) you may hand to specialists.

    Returns:
        A list of two or more such dicts. The 30-Day Challenge wants at least an
        **exercise** specialist and a **nutrition** specialist; a **mindfulness
        / sleep** one is a natural third.

    Hint:
        Keep each prompt narrow - that focus is the whole point. Copy the shape
        from Deep Agents Task 12's ``specialist(name, desc, expertise)`` helper,
        then write prompts in your own words.
    """
    wisher = {
        "name": "wish_planner",
        "description": "Subagent to create wishing plans.",
        "system_prompt": (
            "You are an expert on character team synergies and as such know how to "
            "plan for wish pulls, including constellations, signature weapons, and "
            "support characters."
            "You must be used to do any wish planning, including wishing for any characters "
            "for the purposes of making synergystic teams. "
            "Use the `search_guide` tool in case you need to look up a character's synergistic teams. "
            "Remember that you should respect the user's favorite characters and aim to "
            "improve them over blindly chasing meta."
        ),
        "model": worker,
        "tools": tools,
        "skills": ["/skills/wish_planner"]
    }
    builder = {
        "name": "character_builder",
        "description": "Subagent to research and create build guides.",
        "system_prompt": (
            "You are an expert on how to build Genshin characters. "
            "You must be used to determine anything relating to character building, such as "
            "character levels and ascencions, weapons, talents, artifacts, or even just how "
            "to improve a character or characters in general. "
            "If you need to look up which artifacts to prioritize, use the `search_guide` tool. "
            "Make sure to prioritize building the user's favorite characters, "
            "then any supports to make their favorites good."
        ),
        "model": worker,
        "tools": tools,
        "skills": ["/skills/character_builder"]
    }
    return [wisher, builder]
    # exercise_specialist = {
    #     "name": "Coach",
    #     "description": "Researches wellness topics pertaining to exercise and physical fitness.",
    #     "system_prompt": "You are a fitness coach who is an expert on exercise and physical fitness.",
    #     "model": worker,
    #     "tools": tools,
    # }
    # nutrition_specialist = {
    #     "name": "Nutritionist",
    #     "description": "Researches wellness topics pertaining to nutrition, like diet and meal planning.",
    #     "system_prompt": "You are a nutritionist who knows how to create healthy and delicious meals.",
    #     "model": worker,
    #     "tools": tools,
    # }
    # mindfulness_specialist = {
    #     "name": "Therapist",
    #     "description": "Researches wellness topics pertaining to mental health and mindfulness practices.",
    #     "system_prompt": "You are a therapist with a particular focus on mindfulness practices.",
    #     "model": worker,
    #     "tools": tools,
    # }
    # return [exercise_specialist, nutrition_specialist, mindfulness_specialist]
    # raise NotImplementedError("subagents.py: implement build_specialists (Pillar ③)")
