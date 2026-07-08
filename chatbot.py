from langchain_openai import ChatOpenAI
model = ChatOpenAI(model="gpt-4o-mini-2024-07-18", temperature=0.7)
print("Welcome to the Chatbot! Type 'exit' to quit.")
while True:
    user_msg=input()
    print("User:", user_msg)
    if user_msg.lower() == 'exit':
        print("Exiting the chatbot. Goodbye!")
        break
    result=model.invoke(user_msg)
    print("Bot:", result.content)