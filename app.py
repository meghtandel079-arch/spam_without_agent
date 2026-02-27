import streamlit as st
from model import predict_spam

st.set_page_config(page_title="AI Spam Detection Agent")

st.title("📧 AI Spam Detection Agent")

message = st.text_area("Enter Email Message")

def explain_prediction(text, result):
    if result == "spam":
        return "This message contains promotional or suspicious words like 'win', 'free', or 'lottery', which are commonly found in spam emails."
    else:
        return "This message looks like a normal conversation without promotional or suspicious language, so it is classified as not spam."

if st.button("Detect Spam"):
    if message.strip() == "":
        st.warning("Please enter a message")
    else:
        prediction = predict_spam(message)

        if prediction == "spam":
            st.error("🚨 This is SPAM")
        else:
            st.success("✅ This is NOT SPAM")

        explanation = explain_prediction(message, prediction)
        st.info(explanation)