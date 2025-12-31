# from langchain_openai import OpenAI
# from langchain_community.chains import LLMChain , SequentialChain
# from langchain.prompts import PromptTemplate

# llm = OpenAI(temperature=0)

# prompt1 = PromptTemplate(
#     input_variables=["topic"],
#     template = "give me the definition of {topic}"
# )

# chain1 = LLMChain(
#     llm=llm,
#     prompt=prompt1,
#     output_key="Definition"
# )


# prompt2 = PromptTemplate(
#     input_variables = ["Definition"],
#     template = "summarize me the {Definition}"
# )

# chain2 = LLMChain(
#     llm=llm,
#     prompt=prompt2,
#     output_key="Simplified"
# )


# prompt3 = PromptTemplate(
#     input_variables=["Simplified"],
#     template = "summarize {Simplified}"
# )

# chain3 = LLMChain(
#     llm=llm,
#     prompt=prompt3,
#     output_key = "Summary"
# )

# topic = input("enter topic you wanna study : ")

# seq = SequentialChain(
#     chains = [chain1 , chain2 , chain3],
#     input_variables = ["topic"],
#     output_variables = ["Definition" , "Simplified" , "Summary"]
# )

# result = seq.invoke({"topic" : topic})

# print(result)

from dotenv import load_dotenv
load_dotenv()
from langchain_openai import OpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableSequence

# Initialize LLM
llm = OpenAI(temperature=0)

# Prompt 1: definition
prompt1 = PromptTemplate(
    input_variables=["topic"],
    template="Give a short definition of {topic}"
)

# Prompt 2: simplification
prompt2 = PromptTemplate(
    input_variables=["definition"],
    template="Make this simpler: {definition}"
)

# Runnable sequence (modern SequentialChain)
chain = RunnableSequence(
    prompt1,
    llm,
    lambda text: {"definition": text},
    prompt2,
    llm
)

# Run
result = chain.invoke({"topic": "LangChain"})
print(result)
