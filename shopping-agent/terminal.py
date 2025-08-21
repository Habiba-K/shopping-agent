import google.generativeai as genai
from dotenv import load_dotenv
import os
# Load environment variables from .env file
load_dotenv()
# Set the API key for Google Generative AI
genai.configure(api_key=os.environ["GEMINI_API_KEY"])

    # Create a chat model instance
model = genai.GenerativeModel(model_name="gemini-2.0-flash") #object

while True:
    user_input = input("Enter your question (or 'exit' to quit): ")
    if user_input.lower() == 'exit':
        print("Thanks for Chatting. Goodbye!")
        break
    # Generate a response from the model
    response = model.generate_content(user_input)
    # Print the response from the model
    print(response.text)
    # Start a conversation with the model
