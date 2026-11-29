"""Stage 4: run the agent and shape its messages into the AskResponse contract.

`build_agent` is written for you (it just composes your three stubs). `answer_question`
is YOURS — and it is the real lesson of the week: an agent emits a sprawling list of
messages; an API promises one clean, validated object. You close that gap here.
"""

import re
from pathlib import Path

from langchain_core.messages import HumanMessage
from langchain_core.runnables import Runnable

from .graph import build_agent_graph
from .index import build_retriever
from .schemas import AskRequest, AskResponse, Source, TraceStep
from .tools import (
    build_web_search_tool, make_semantic_search_tool, make_metadata_search_tool,
    SEMANTIC_SEARCH_TOOL_NAME, METADATA_SEARCH_TOOL_NAME, NO_CHUNKS_FOUND, MORE_CHUNKS_FOUND, MORE_ARGS_REQUIRED
)


def build_agent(corpus_path: Path, k: int = 3) -> Runnable:
    """Compose the three stubs into one ready agent. Called ONCE at startup by api.py.

    This is the plumbing that shows how your pieces fit: an index -> a tool over it ->
    a graph that can call the tools. It will raise NotImplementedError until the three
    stubs it calls are filled in.

    The agent gets a second source for free: `build_web_search_tool()` (written for you)
    returns a Tavily tool when `TAVILY_API_KEY` is set, and `None` otherwise. We append it to
    the tool list, so the agent can reach the live web the moment you add a key — and the graph
    needs no change, because `build_agent_graph` takes the whole list.
    """
    retriever = build_retriever(corpus_path, k=k)
    search_tool = make_semantic_search_tool(retriever)
    keyword_tool = make_metadata_search_tool(retriever)
    tools = [search_tool, keyword_tool]
    web_search = build_web_search_tool()  # None unless TAVILY_API_KEY is set
    if web_search is not None:
        tools.append(web_search)
    return build_agent_graph(tools)


def answer_question(request: AskRequest, agent: Runnable) -> AskResponse:
    """Run the agent for one question and build the AskResponse.

    Args:
        request: the validated AskRequest (question + k).
        agent: the compiled graph from build_agent().

    Returns:
        An AskResponse: the final answer, whether retrieval was used, the cited sources,
        and the trace.

    Walk the message list the agent returns and pull four things out of it:

      result = agent.invoke({"messages": [HumanMessage(content=request.question)]})
      messages = result["messages"]

      1. answer         -> the last message's `.content`.
      2. trace          -> one TraceStep per interesting message: an AI message with
                           `.tool_calls` is a "agent" step whose detail names the tool and
                           args; a ToolMessage is a "tools" step whose detail is its result.
      3. used_retrieval -> True if the wellness search tool appears anywhere in the trace.
                           Match it by name, e.g. `tools.SEMANITC_SEARCH_TOOL_NAME`.
      4. sources        -> parse the ToolMessages. Each block the tool emitted starts with
                           `[source chunk_id=<n> score=<x>]` (see tools.SOURCE_LINE), followed
                           by the chunk text. Turn each block into a Source(chunk_id, score,
                           preview=<first ~160 chars>). This is exactly the structured-output
                           seam from the notebook: messy text in, typed objects out.

    If web search is enabled (a `TAVILY_API_KEY` is set), its ToolMessages show up in the trace
    too — but they don't match `SOURCE_LINE`, so a parser that keys off that prefix naturally
    skips them. That's correct: `sources` cite the guide; the web step is visible in `trace`.

    Hint: message role is `getattr(msg, "type", None)` -> "human" | "ai" | "tool". Tool calls
    live on `getattr(msg, "tool_calls", None)`. A ToolMessage carries `.name` and `.content`.
    Keep this function pure data-shaping — no model or retriever calls happen here.
    """
    result = agent.invoke({"messages": [HumanMessage(content=request.question)]})
    
    used_retrieval, sources, trace = False, [], []
    for msg in result["messages"]:
        if getattr(msg, "tool_calls", None):
            for tc in msg.tool_calls:
                trace.append(TraceStep(node="agent", detail=f"name={tc['name']}, args={tc['args']}"))
        elif getattr(msg, "type", None) == "tool":
            if msg.name in [SEMANTIC_SEARCH_TOOL_NAME, METADATA_SEARCH_TOOL_NAME]:
                used_retrieval = True
                source_chunks = re.split(r"\n\n", msg.content)
                for chunk in source_chunks:
                    if chunk in [NO_CHUNKS_FOUND, MORE_CHUNKS_FOUND, MORE_ARGS_REQUIRED]:
                        continue
                    source = re.search(r"\[source chunk_id=(\d+) score=([\d.]+)\] ([\s\S]*)", chunk)
                    sources.append(Source(chunk_id=int(source.group(1)), score=float(source.group(2)), preview=source.group(3)[:160]))
            trace.append(TraceStep(node="tool", detail=msg.content))
    
    return AskResponse(answer=result["messages"][-1].content, used_retrieval=used_retrieval, sources=sources, trace=trace)
