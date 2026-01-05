from typing import TypedDict
from openai import OpenAI
from langgraph.graph import StateGraph, END
from pathway_app import query_vector_store

client = OpenAI()

class AgentState(TypedDict):
    question: str
    context: str
    answer: str

def retrieve_context(state: AgentState) -> AgentState:
    context = query_vector_store(state["question"])
    return {
        "question": state["question"],
        "context": context,
        "answer": ""
    }

def reason(state: AgentState) -> AgentState:
    prompt = f"""
Use ONLY the context below to answer.

Context:
{state['context']}

Question:
{state['question']}
"""
    response = client.chat.completions.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}]
    )

    return {
        "question": state["question"],
        "context": state["context"],
        "answer": response.choices[0].message.content
    }

graph = StateGraph(AgentState)
graph.add_node("retrieve", retrieve_context)
graph.add_node("reason", reason)
graph.set_entry_point("retrieve")
graph.add_edge("retrieve", "reason")
graph.add_edge("reason", END)

agent_executor = graph.compile()

def ai_agent(question: str) -> str:
    result = agent_executor.invoke({"question": question})
    return result["answer"]
