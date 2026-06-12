from typing import TypedDict
from typing import Dict
from typing import List

class AgentState(TypedDict):
    user_query: str
    order_id: int
    customer_data: Dict
    order_data: Dict
    decision: str
    reason: str
    ai_response: str
    logs: List[str]