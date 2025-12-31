from langchain import OpenAI , PromptTemplate , LLMChain

llm = OpenAI(temperature=0.1)

template = "Explain me {topic} in 5 precise key points."

prompt = PromptTemplate(input_variable="topic" , template=template)

chain = LLMChain(llm=llm , prompt=prompt) #or it can be chain = prompt | model

topic = input("ENTER TOPIC YOU WANNA STUDY : ")

response = chain.invoke({"topic" : topic})

print(response)


#this one is llm chain , no sequential chains , it has only model + prompt