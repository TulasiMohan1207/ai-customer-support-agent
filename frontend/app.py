import requests
import streamlit as st
import pandas as pd

# Page Config

st.set_page_config(
    page_title="AI Customer Support Agent",
    page_icon="🤖",
    layout="wide"
)
st.title("🤖 AI Customer Support Agent")
st.markdown("---")

# Layout

col1, col2 = st.columns([1, 1])

# Customer Chat

with col1:
    st.subheader("💬 Customer Chat")
    user_message = st.text_input(
        "Enter your refund request",
        placeholder="Example: refund order 10"
    )
    if st.button("Submit Request"):
        if user_message.strip():
            try:
                response = requests.post(
                    "http://127.0.0.1:8000/chat",
                    json={
                        "message": user_message
                    }
                )
                result = response.json()
                st.session_state["result"] = result
                st.session_state["user_message"] = user_message
            except Exception as e:
                st.error(
                    f"API Error: {str(e)}"
                )

    # Conversation View

    if "result" in st.session_state:
        st.markdown("---")
        st.subheader("💬 Conversation")
        with st.chat_message("user"):
            st.write(
                st.session_state.get(
                    "user_message",
                    ""
                )
            )
        with st.chat_message("assistant"):
            st.write(
                st.session_state["result"].get(
                    "ai_response",
                    "No response generated."
                )
            )

# Admin Dashboard

with col2:
    st.subheader("📊 Admin Dashboard")
    if "result" in st.session_state:
        result = st.session_state["result"]
        decision = result.get(
            "decision",
            "UNKNOWN"
        )
        reason = result.get(
            "reason",
            ""
        )

        # Decision Status

        if decision == "APPROVED":
            st.success(
                f"✅ Decision: {decision}"
            )
        elif decision == "REJECTED":
            st.error(
                f"❌ Decision: {decision}"
            )
        else:
            st.warning(
                f"⚠️ Decision: {decision}"
            )
        st.info(reason)

        # Metrics

        metric_col1, metric_col2 = st.columns(2)
        metric_col1.metric(
            "Decision",
            decision
        )
        metric_col2.metric(
            "Order Amount",
            f"${result['order']['amount']}"
        )
        st.markdown("---")

        # AI Response
        st.subheader(
            "🤖 AI Customer Response"
        )
        st.write(
            result.get(
                "ai_response",
                "No AI response generated."
            )
        )
        st.markdown("---")

        # Agent Logs

        st.subheader(
            "🧠 Agent Reasoning Logs"
        )
        logs = result.get(
            "logs",
            []
        )
        for log in logs:
            st.markdown(
                f"- {log}"
            )
        st.markdown("---")

        # Customer Data

        st.subheader(
            "👤 Customer Data"
        )
        customer_df = pd.DataFrame(
            [result.get("customer", {})]
        )
        st.dataframe(
            customer_df,
            use_container_width=True,
            hide_index=True
        )
        st.markdown("---")

        # Order Data

        st.subheader(
            "📦 Order Data"
        )
        order_df = pd.DataFrame(
            [result.get("order", {})]
        )
        st.dataframe(
            order_df,
            use_container_width=True,
            hide_index=True
        )