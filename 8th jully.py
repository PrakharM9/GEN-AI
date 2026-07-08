from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
import os
Chat_prompt=ChatPromptTemplate.from_messages(
    [('system','You are helpful {domain} expert'),
    ('human','Tell me something about the {topic}')]
)
result = (Chat_prompt | ChatOpenAI()).invoke({
    "domain":"healthcare",
    "topic":"cancer"
})
print(result.content)