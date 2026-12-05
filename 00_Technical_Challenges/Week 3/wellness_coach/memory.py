"""Pillar ④ - Memory: remember the user across conversations.  ✏️ YOURS TO WRITE.

This is the Session 5 store, now living inside the harness (Deep Agents, Task 8).
The checkpointer gives memory *within* one conversation; the **store** gives
memory *across* conversations - so when Sam starts a fresh chat tomorrow, the
coach still knows about the bad knee and the peanut allergy without being told
again. You expose that store to the agent as two tools it can call.

Two functions:

    build_store()                 -> a semantic InMemoryStore (embeddings on)
    make_memory_tools(store, user_id) -> [remember_preference, recall_preferences]

Reference: Session 5 ``aimakerspace/stores.py`` (``create_memory_store``) and the
Deep Agents notebook, Task 8 (``remember_fact`` / ``recall_facts``). Read them,
then write your own - pasting them in is not the assignment.
"""

from __future__ import annotations

from langgraph.store.memory import InMemoryStore

from langchain_openai import OpenAIEmbeddings
from langchain_core.tools import tool

EMBED_MODEL = "text-embedding-3-small"
EMBED_DIMS = 1536


def build_store() -> InMemoryStore:
    """Create the long-term memory store, with semantic (embedding) search on.

    The coach recalls preferences *by meaning* ("suggest a snack" should surface
    "allergic to peanuts"), which needs an embedding index, not exact-key lookup.

    Returns:
        An ``InMemoryStore`` configured with an ``index`` of ``{"embed": <an
        OpenAIEmbeddings over EMBED_MODEL>, "dims": EMBED_DIMS}``.

    Hint:
        One ``OpenAIEmbeddings(...)`` and one ``InMemoryStore(index={...})``.
        See ``create_memory_store`` in Session 5's ``aimakerspace/stores.py``.

    ⚠️  In-memory means it is forgotten when the process exits. That's fine for
        the core challenge (one run, many conversations); making it survive a
        restart - SqliteStore / PostgresStore - is the headline Step 4 swap.
    """
    embeddings = OpenAIEmbeddings(model=EMBED_MODEL)
    return InMemoryStore(index={"embed": embeddings, "dims": EMBED_DIMS})
    # raise NotImplementedError("memory.py: implement build_store (Pillar ④)")


def make_memory_tools(store: InMemoryStore, user_id: str) -> list:
    """Build the two tools that let the coach write and read the store.

    Both tools must close over ``store`` and a per-user namespace (so one
    person's preferences never leak into another's - e.g. ``(user_id,
    "preferences")``).

    Args:
        store: the store from ``build_store``.
        user_id: whose memory this is - scopes the namespace.

    Returns:
        A list of exactly two ``@tool`` functions:

        - ``remember_preference(preference: str) -> str`` - save one durable fact
          about the user (a goal, constraint, injury, allergy, or preference)
          under this user's namespace, then confirm it.
        - ``recall_preferences(query: str) -> str`` - semantic-search this user's
          namespace and return what relates to the query (or a clear "nothing
          yet" string).

    Hint:
        ``store.put(namespace, key, {"text": ...})`` to save (a ``uuid`` makes a
        fine key); ``store.search(namespace, query=..., limit=...)`` to recall -
        each hit's ``.value["text"]`` is what you stored. This is Deep Agents
        Task 8's ``remember_fact`` / ``recall_facts``, scoped to ``user_id``.
    """    
    @tool
    def remember_preference(preference: str) -> str:
        """
        Tool to save one durable fact about the user (e.g. a goal, constraint,
        injury, allergy, or preference) under this user's namespace. Returns a
        confirmation string.

        Args:
            preference: The fact to remember about the user.
        """
        import uuid

        ns = (user_id, "preferences")
        uuid = uuid.uuid4()
        store.put(ns, uuid, {"text": preference})
        return "Preference has been stored."
        # raise NotImplementedError("remember_preference body not yet filled")

    @tool
    def recall_preferences(query: str) -> str:
        """
        Tool to search the user's namespace and return what relates to the query.

        Args:
            query: The query string to search for in the user's preferences.
        """
        ns = (user_id, "preferences")
        results = store.search(ns, query=query, limit=5)
        if not results:
            return "No preferences yet."
        return "\n".join(hit.value["text"] for hit in results)
        # raise NotImplementedError("recall_preference body not yet filled")

    return [remember_preference, recall_preferences]
    # raise NotImplementedError("memory.py: implement make_memory_tools (Pillar ④)")
