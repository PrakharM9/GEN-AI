from langchain_openai import ChatOpenAI

# LangChain automatically loads the key from the environment
model = ChatOpenAI(model="gpt-4o-mini-2024-07-18", temperature=0.7)

prompt1 = "Tell me about Bill Gates"
result1 = model.invoke(prompt1)
print(result1.content)