import os

from langchain_classic.chains.qa_with_sources.stuff_prompt import template
from langchain_ollama import ChatOllama
import streamlit as st
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

llm = ChatOllama(model="llama3:8b")

title_prompt =PromptTemplate(
    input_variables=["topic"],
    template="""you are an experienced speech writer.
    You need to craft an impactful title for a speech on the following topic :{topic}
    Answer with exactly one title
    """
)

speech_prompt =PromptTemplate(
    input_variables=["title" , "emotion"],
    template="""you need to write a powerful speech with the {emotion} emotion of 300 words
     for the following title:{title}
     """
)

first_chain = title_prompt | llm | StrOutputParser()
second_chain = speech_prompt | llm

final_chain = first_chain |(lambda title:{"title": title, "emotion": emotion}) | second_chain

st.title("Speech Generator")
topic = st.text_input("enter the topic")
emotion = st.text_input("enter the emotion")


if topic:
    response = final_chain.invoke(
        {
            "topic": topic,
        }
    )
    st.write(response)

