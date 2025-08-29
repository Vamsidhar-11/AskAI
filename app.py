### importing libraries
import streamlit as st
from langchain_community.llms import Ollama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
import os

### setting environment & API keys
load_dotenv()

os.environ["LANGCHAIN_API_KEY"]=os.getenv("LANGCHAIN_API_KEY")

### prompt template
prompts=ChatPromptTemplate.from_messages([
    ("system","you are an helpful ai assistant, so respond the questions that user asked"),
    ("user","question:{question}")
])

### loading LLM
llm=Ollama(model="gemma3:1b")
output_parser=StrOutputParser()

### chain
chain=prompts|llm|output_parser

### streamlit part
st.title("Simple GenAI app with langchain")
text_inp=st.text_input("ask what is in your mind?")
if text_inp:
    st.write(chain.invoke({"question":text_inp}))
