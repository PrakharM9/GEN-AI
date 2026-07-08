import os
# from openai import OpenAI
# client = OpenAI()

# response = client.responses.create(
# model="gpt-5.5",
# input="Write a one-sentence bedtime story about a unicorn."
# )

# print(response.output_text)

from langchain_openai import ChatOpenAI

# LangChain automatically loads the key from the environment
model = ChatOpenAI(model="gpt-4o-mini-2024-07-18")

prompt1 = "Tell me about LPU"
result1 = model.invoke(prompt1)
print(result1.content)