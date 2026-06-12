import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.3,
    google_api_key=os.getenv("GOOGLE_API_KEY")
)

def generate_customer_response(
    customer_name,
    decision,
    reason,
    order_data
):
    prompt = f"""
    You are an AI Customer Support Agent.

    The customer has requested a refund.

    Customer Name: {customer_name}
    Product: {order_data['product_name']}
    Decision: {decision}
    Reason: {reason}

    Instructions:
    - Respond only about the refund request.
    - If APPROVED, explain the refund was approved.
    - If REJECTED, explain why the refund was denied.
    - If MANUAL_REVIEW, explain the refund request has been escalated for manual review.
    - Do not talk about order processing or shipping.
    - Be professional and concise.
    """
    response = llm.invoke(prompt)
    return response.content