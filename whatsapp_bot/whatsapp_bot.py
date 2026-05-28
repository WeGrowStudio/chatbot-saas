
from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse
from openai import OpenAI
import os
from dotenv import load_dotenv

# Load your secret keys
load_dotenv()

# Initialize the Flask Server
app = Flask(__name__)

# Point the AI client to Groq
client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

# This is the "Webhook" - the exact URL Twilio will send WhatsApp messages to
@app.route("/whatsapp", methods=["POST"])
def whatsapp_reply():
    # 1. Grab the text message the user sent from WhatsApp
    incoming_msg = request.values.get("Body", "").strip()

    # 2. Send that message to the AI
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "system", "content": "You are a helpful business chatbot. Keep your answers short, friendly, and formatted for WhatsApp."},
            {"role": "user", "content": incoming_msg}
        ]
    )
    
    # Extract the AI's text response
    ai_response = response.choices[0].message.content

    # 3. Package the response into Twilio's format to send back to the phone
    twilio_response = MessagingResponse()
    msg = twilio_response.message()
    msg.body(ai_response)

    return str(twilio_response)

# THIS IS THE CRITICAL PART YOU WERE MISSING!
# This tells Windows to actually turn the server on.
if __name__ == "__main__":
    app.run(port=5000, debug=True)