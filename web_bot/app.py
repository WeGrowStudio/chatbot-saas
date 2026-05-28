try:
    import streamlit as st  # type: ignore[import]
except ModuleNotFoundError as exc:
    raise ModuleNotFoundError(
        "The 'streamlit' package is required. Install it with 'pip install streamlit'."
    ) from exc

from openai import OpenAI
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# SEO and Page Config
st.set_page_config(
    page_title="WeGrow Studio | AI Business Chatbot",
    page_icon="🤖",  # You can use an emoji or a URL to your logo
    layout="centered",
    menu_items={
        'Get Help': 'https://yourwebsite.com/help',
        'Report a bug': "https://yourwebsite.com/bug",
        'About': "Welcome to WeGrow Studio's AI Chatbot!"
    }
)

# Point the OpenAI client to Groq's free servers
client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

st.title("Business Chatbot")

# FAQ section
faq_options = {
    "restaurant": ["Menu?", "Timings?", "Booking table?"],
    "clinic": ["Doctor availability?", "Fees?", "Book appointment?"],
    "shop": ["Product availability?", "Store hours?", "Order status?"]
}

business_type = st.selectbox("Choose business type:", list(faq_options.keys()))
question = st.text_input("Ask me anything:")

if question:
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",  # Updated to Groq's active LLaMA 3.1 model
        messages=[{"role": "user", "content": question}]
    )
    st.write(response.choices[0].message.content)

# Lead capture form
st.subheader("Leave your details")
name = st.text_input("Name")
phone = st.text_input("Phone")
email = st.text_input("Email")
if st.button("Submit"):
    st.success(f"Lead captured: {name}, {phone}, {email}")

# Booking form
st.subheader("Book an appointment/table")
date = st.date_input("Select date")
time = st.time_input("Select time")
if st.button("Book"):
    st.success(f"Booking confirmed for {date} at {time}")