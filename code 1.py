from langchain_google_genai import ChatGoogleGenerativeAI
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", max_output_tokens=3000,temperature=1.2)
response = llm.invoke("Tell me about LPU in 10 lines.")
print(response.content)