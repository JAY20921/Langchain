from langchain_groq import ChatGroq
import streamlit as st
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
load_dotenv()
st.header("Research Tool")
model = ChatGroq(model="llama-3.1-8b-instant",temperature=0.7)

paper_input = st.selectbox("Select Research Paper Name", ["Attention Is All You Need", "BERT: Pre-training of Deep Bidirectional Transformers", "GPT-3: Language Models are Few-Shot Learners", "Diffusion Models Beat GANs on Image Synthesis"])

style_input = st.selectbox("Select Explanation Style", ["Beginner-Friendly", "Technical", "Code-Oriented", "Mathematical"])

length_input = st.selectbox("Select Explanation Length", ["Short (1-2 paragraphs)", "Medium (3-5 paragraphs)", "Long (detailed explanation)"])

user_input = st.text_area("Enter your query")

prompt = """Please summarize the research paper titled {paper_input}
Explain Style: {style_input} 
Explain length: {length_input}
Additional user query: {user_input}

1. Mathematical Details:
    Include relevant mathematical equations in the paper.
    Explain mathematical concepts using simple, intuitive code snippets where applicable.
2. Analogies
    Use relatable analogies to simply complex ideas.
    If certain information is not available in the paper, respond with: "Insufficient information available" instead of guessing.
    Ensure the summary is clear, accurate, and aligned with the provided style and length.
"""
template = PromptTemplate(
    input_variables=["paper_input", "style_input", "length_input", "user_input"],
    template=prompt
)
if st.button("Summarize"):
    chain = template | model
    chain.invoke ({
        "paper_input": paper_input,
        "style_input": style_input,
        "length_input": length_input,
        "user_input": user_input
    })
    final_prompt = template.invoke({
        "paper_input": paper_input,
        "style_input": style_input,
        "length_input": length_input,
        "user_input": user_input
    })
    response = model.invoke(final_prompt)
    st.write(response.content)
