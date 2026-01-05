import os
from dotenv import load_dotenv
from langchain_openai import AzureChatOpenAI
from langchain_core.messages import HumanMessage

# Load environment variables from .env file
load_dotenv()


def main():
    # Initialize Azure OpenAI using environment variables
    llm = AzureChatOpenAI(
        azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
        azure_deployment=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME"),
        api_version=os.getenv("AZURE_OPENAI_API_VERSION", "2024-02-15-preview"),
        api_key=os.getenv("AZURE_OPENAI_API_KEY"),
        temperature=float(os.getenv("AZURE_OPENAI_TEMPERATURE", "0.7")),
        max_tokens=int(os.getenv("AZURE_OPENAI_MAX_TOKENS", "1000")),
    )

    # Example usage
    messages = [HumanMessage(content="Hello! What is LangChain?")]
    response = llm.invoke(messages)
    print(response.content)


if __name__ == "__main__":
    main()
