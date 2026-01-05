import os
from dotenv import load_dotenv
from langchain_openai import AzureChatOpenAI
from langchain_core.messages import HumanMessage

# Load environment variables from .env file
load_dotenv()

# Initialize Azure OpenAI
llm = AzureChatOpenAI(
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
    azure_deployment=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME"),
    api_version=os.getenv("AZURE_OPENAI_API_VERSION", "2024-02-15-preview"),
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    temperature=0.7,
)

# Test with a simple question
print("Testing Azure OpenAI...")
print("-" * 50)

messages = [HumanMessage(content="What is LangChain? Answer in one sentence.")]
response = llm.invoke(messages)

print(f"Question: What is LangChain?")
print(f"Answer: {response.content}")
print("-" * 50)
print("✅ Test successful!")

