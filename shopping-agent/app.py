import os
import google.generativeai as genai
import chainlit as cl
from dotenv import load_dotenv
# Load environment variables from .env file
load_dotenv()
# Set the API key for Google Generative AI
gemini_api_key = os.getenv("GEMINI_API_KEY")
# Create a chat model instance
genai.configure(api_key="gemini-api_key")  # object
model = genai.GenerativeModel(model_name="gemini-2.0-flash")
@cl.on_chat_start
async def start_chat():
    await cl.Message(
        content="Hello! how can I help you."
    ).send()

@cl.on_message
async def handle_message(message: cl.Message):
    # Print the message received from the user
    print(f"Received message: {message.content}")
    # Generate a response from the model
    response = model.generate_content(message.content)