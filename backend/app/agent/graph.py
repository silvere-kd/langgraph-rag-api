# backend/app/agent/graph.py

from typing import TypedDict, List, Callable, Awaitable
from langgraph.graph import StateGraph, END

class RAGState(TypedDict):
    question: str
    context: List[str]
    answer: str

class GraphBuilder:
    """
    Builds an async LangGraph that runs: retrieve -> generate.
    """

    def __init__(
            self,
            retrieve_fn: Callable[[str], List[str]],
            generate_fn: Callable[[str, List[str]], Awaitable[str]],
    ):
        self.retrieve_fn = retrieve_fn
        self.generate_fn = generate_fn

    def build(self):
        g = StateGraph(RAGState)

        async def retrieve_node(state: RAGState) -> RAGState:
            ctx = self.retrieve_fn(state["question"]) or []
            return {**state, "context": ctx}
        
        async def generate_node(state: RAGState) -> RAGState:
            answer = await self.generate_fn(state["question"], state.get("context", []))
            return {**state, "answer": answer}
        
        g.add_node("retrieve", retrieve_node)
        g.add_node("generate", generate_node)
        g.set_entry_point("retrieve")
        g.add_edge("retrieve", "generate")
        g.add_edge("generate", END)
        return g.compile()
