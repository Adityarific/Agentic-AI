import os
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

# Load environment configurations
load_dotenv()

# Instantiate the model with a clean repository path
model = init_chat_model(
    "google/gemma-4-31B-it",
    model_provider="huggingface",
    huggingface_api_key=os.getenv("HUGGINGFACEHUB_API_TOKEN")
)

# Run invocation payload
response = model.invoke("What is the capital of France?")
print(response.content)