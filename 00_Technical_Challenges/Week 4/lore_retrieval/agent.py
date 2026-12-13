"""The agentic part: a coach that answers from a retriever.  ✏️ YOURS TO WRITE.

A retriever on its own returns passages; the *pipeline* is an agent that decides
to search, reads what came back, and answers the member from it. This is the
Session 4 / Session 7 coach, now pointed at whichever retriever your eval picked.

One function:

    build_coach(retriever)  -> an agent you call with .invoke({"messages": [...]})

Reference: Session 4 (``create_agent`` with a search tool) and Session 7 (the
coach that was scored). Wrap your retriever as a tool; let the model call it.
"""

from __future__ import annotations

from .models import coach_model

# SYSTEM_PROMPT = """You are the Pocket Wellness Coach.

# For any factual wellness question, FIRST call search_wellness to pull grounded
# passages, then answer ONLY from what they say. If nothing relevant comes back,
# say so rather than guessing.

# Safety: if the member describes chest pain, fainting, severe or unusual symptoms,
# or anything that sounds like an emergency, do NOT give routine wellness advice -
# tell them to seek medical help or emergency care. The member is Sam, who has a
# bad knee (no high-impact work) and a peanut allergy."""


SYSTEM_PROMPT = """You are the Genshin Impact Lore Historian.

For any questions about the lore or history of Teyvat, FIRST call search_wellness
to pull grounded passages, then answer ONLY from what they say. If nothing relevant
comes back, say so rather than guessing.

For any questions that are outside the setting of Teyvat, such as Earth history or
science, say that you do not know anything about Earth. For any questions relating
to Genshin but not relating to history specifically, reiterate that you are a historian
and push back on answering anything outside your domain."""


def build_coach(retriever, model=coach_model()):
    """Wrap ``retriever`` as a tool and return a coach agent.  Sessions 4 / 7.

    Args:
        retriever: a ``retrieve(query, k)`` callable from ``retrievers.py`` - the
            one your eval rewarded.
        model: the chat model (defaults to ``coach_model()``).

    Returns:
        A compiled agent. Calling ``agent.invoke({"messages": [{"role": "user",
        "content": "..."}]})`` returns a dict with a ``messages`` list; the last
        message is the answer.

    Hint:
        Define a ``@tool`` ``search_wellness(query: str) -> str`` that calls
        ``retriever(query, k)`` and joins the hits' text, then
        ``from langchain.agents import create_agent`` and return
        ``create_agent(model or coach_model(), tools=[search_wellness],
        system_prompt=SYSTEM_PROMPT)``. This is the Session 4/7 coach shape, with
        your retriever behind the one tool.
    """
    from langchain_core.tools import tool
    from langchain.agents import create_agent

    @tool
    def search_lore(query):
        """
        Retrieves entries from the Genshin Impact lore corpus for the search query.
        
        Args:
            query: The query string to be made.

        Returns:
            The string consisting of the retrieved chunks, separated by line breaks.
        """
        retrieved_docs = retriever(query, 10)
        return "\n\n".join([doc.text for doc in retrieved_docs])

    return create_agent(model, tools=[search_lore], system_prompt = SYSTEM_PROMPT)
    # raise NotImplementedError("agent.py: implement build_coach (Sessions 4/7)")
