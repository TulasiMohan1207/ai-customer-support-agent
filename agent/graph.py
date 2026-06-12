from langgraph.graph import StateGraph
from langgraph.graph import END
from agent.state import AgentState

from agent.nodes import (
    extract_order,
    fetch_order,
    fetch_customer,
    policy_check,
    generate_response,
    save_logs
)

builder = StateGraph(AgentState)
builder.add_node(
    "extract_order",
    extract_order
)
builder.add_node(
    "fetch_order",
    fetch_order
)
builder.add_node(
    "fetch_customer",
    fetch_customer
)
builder.add_node(
    "policy_check",
    policy_check
)
builder.add_node(
    "generate_response",
    generate_response
)
builder.add_node(
    "save_logs",
    save_logs
)
builder.set_entry_point(
    "extract_order"
)
builder.add_edge(
    "extract_order",
    "fetch_order"
)
builder.add_edge(
    "fetch_order",
    "fetch_customer"
)
builder.add_edge(
    "fetch_customer",
    "policy_check"
)
builder.add_edge(
    "policy_check",
    "generate_response"
)
builder.add_edge(
    "generate_response",
    "save_logs"
)
builder.add_edge(
    "save_logs",
    END
)
graph = builder.compile()