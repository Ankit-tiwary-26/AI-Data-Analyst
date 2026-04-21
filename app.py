import streamlit as st
import pandas as pd
from agent import run_agent

# ------------------ PAGE CONFIG ------------------
st.set_page_config(page_title="AI Data Analyst Pro", layout="wide")

# ------------------ TITLE ------------------
st.title("📊 AI Data Analyst Pro")
st.markdown("Upload your dataset and chat with it like ChatGPT 🚀")

# ------------------ FILE UPLOAD ------------------
uploaded_file = st.file_uploader("📂 Upload CSV file", type=["csv"])

if uploaded_file is not None:
    try:
        # Load dataset
        df = pd.read_csv(uploaded_file)

        st.success("✅ File uploaded successfully!")

        # ------------------ DATA PREVIEW ------------------
        with st.expander("📄 Dataset Preview"):
            st.dataframe(df.head())

        # ------------------ DATA INFO ------------------
        with st.expander("📌 Dataset Info"):
            st.write(f"Rows: {df.shape[0]}")
            st.write(f"Columns: {df.shape[1]}")
            st.write("Column Names:", list(df.columns))

        # ------------------ SESSION STATE ------------------
        if "messages" not in st.session_state:
            st.session_state.messages = []

        st.subheader("💬 Chat with your data")

        # ------------------ CHAT INPUT ------------------
        query = st.chat_input("Ask anything about your dataset...")

        if query:
            # Save user message
            st.session_state.messages.append({
                "role": "user",
                "content": query
            })

            # Run AI agent
            with st.spinner("🤖 AI is analyzing your data..."):
                result = run_agent(query, df)

            # Save response
            st.session_state.messages.append({
                "role": "assistant",
                "content": result
            })

        # ------------------ DISPLAY CHAT ------------------
        for msg in st.session_state.messages:
            if msg["role"] == "user":
                st.chat_message("user").write(msg["content"])

            else:
                st.chat_message("assistant").write(msg["content"].get("text", ""))

                # ------------------ SHOW PLOT ------------------
                # Show multiple plots
            if "plots" in msg["content"]:
                for fig in msg["content"]["plots"]:
                    st.plotly_chart(fig, use_container_width=True)

                # ------------------ SHOW GENERATED CODE ------------------
                if "code" in msg["content"]:
                    with st.expander("🧾 View Generated Python Code"):
                        st.code(msg["content"]["code"], language="python")

    except Exception as e:
        st.error(f"❌ Error loading file: {str(e)}")

else:
    st.info("👆 Upload a CSV file to start analyzing your data")

# ------------------ FOOTER ------------------
st.markdown("---")
st.markdown("⚡ Built with Streamlit + AI Agent")