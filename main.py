import os
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

load_dotenv()

model = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.3,
    max_tokens=1000
)

prompt = ChatPromptTemplate.from_messages([
    "system" , "you are an programming teacher,you have to explain topics in 5 key points only",
    "user" , "explain me {topic} precisely."
])

topic = input("ENTER TOPIC YOU WANNA STUDY : ")

chain = prompt | model

response = chain.invoke({"topic" : topic})

print("\n your answer : \n")

print(response.content)