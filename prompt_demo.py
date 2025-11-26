import os

from langchain_classic.chains.qa_with_sources.stuff_prompt import template
from langchain_ollama import ChatOllama
import streamlit as st
from langchain_core.prompts import PromptTemplate

llm = ChatOllama(model="llama3:8b")
prompt_template=PromptTemplate(
    input_variables=["country","no_of_para","language"],
    template="""you are an expert in traditional cuisines.you provide info about a specific dis from specific country.
    answer the question:what is the traditional cuisines of {country} answer in {no_of_para} short paragraph in {language}"""
)
st.title("food application")
country = st.text_input("enter the country")
nop = st.number_input("enter the no of paras",min_value=1 , max_value=10)
language = st.text_input("enter the language")

if country:
    response = llm.invoke(prompt_template.format(
        country=country,
        nop=nop,
        language=language
    ))
    st.write(response)

