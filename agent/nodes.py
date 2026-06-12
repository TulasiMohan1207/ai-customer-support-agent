import re
from agent.tools import (
    get_order,
    get_customer,
    check_refund_policy,
    save_log
)
from agent.llm import generate_customer_response

# Extract Order ID

def extract_order(state):
    state["logs"].append(
        "Started refund validation workflow."
    )
    query = state["user_query"]
    match = re.search(r"\d+", query)
    if not match:
        state["decision"] = "REJECTED"
        state["reason"] = (
            "Order ID not found in request."
        )
        state["logs"].append(
            "Failed to extract Order ID."
        )
        return state
    order_id = int(match.group())
    state["order_id"] = order_id
    state["logs"].append(
        f"Extracted Order ID: {order_id}"
    )
    return state

# Fetch Order

def fetch_order(state):
    order = get_order(
        state["order_id"]
    )
    if not order:
        state["decision"] = "REJECTED"
        state["reason"] = (
            "Order not found."
        )
        state["logs"].append(
            "Order lookup failed."
        )
        return state
    state["order_data"] = order
    state["logs"].append(
        f"Order Found: {order['product_name']}"
    )
    return state

# Fetch Customer

def fetch_customer(state):
    customer = get_customer(
        state["order_data"]["customer_id"]
    )
    if not customer:
        state["decision"] = "REJECTED"
        state["reason"] = (
            "Customer not found."
        )
        state["logs"].append(
            "Customer lookup failed."
        )
        return state
    state["customer_data"] = customer
    state["logs"].append(
        f"Customer Found: {customer['name']}"
    )
    return state

# Policy Validation

def policy_check(state):
    result = check_refund_policy(
        state["order_data"]
    )
    state["decision"] = result["decision"]
    state["reason"] = result["reason"]
    state["logs"].append(
        "Refund policy validation completed."
    )
    state["logs"].append(
        f"Policy Validation Result: {result['decision']}"
    )
    state["logs"].append(
        f"Reason: {result['reason']}"
    )
    return state

# Generate AI Response

def generate_response(state):
    response = generate_customer_response(
        customer_name=state["customer_data"]["name"],
        decision=state["decision"],
        reason=state["reason"],
        order_data=state["order_data"]
    )
    state["ai_response"] = response
    state["logs"].append(
        "Generated AI customer response."
    )
    return state

# Save Logs

def save_logs(state):
    order_id = state["order_id"]
    for log in state["logs"]:
        save_log(
            order_id=order_id,
            step="Agent",
            message=log
        )
    return state