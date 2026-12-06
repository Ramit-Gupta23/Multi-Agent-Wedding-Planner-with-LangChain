from langchain.chat_models import init_chat_model
from dotenv import load_dotenv

load_dotenv()

gemini_model = init_chat_model(
    "gemini-3.5-flash",
    model_provider="google_genai"
)


# print(gemini_model.invoke("Hello, how are you?").content)