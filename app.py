import streamlit as st
from langchain_ollama import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# --------------------------
# Page Configuration
# --------------------------
st.set_page_config(
    page_title="C++ ChatBot",
    page_icon="💻",
    layout="wide"
)

# --------------------------
# Load Model
# --------------------------
llm = OllamaLLM(model="gemma2:2b")

prompt = ChatPromptTemplate.from_messages(
[
(
"system",
"""
You are an expert C++ Programming Teacher.

Rules:
- Explain in simple English.
- Give examples.
- Give code whenever needed.
- Mention time complexity if relevant.
- Use proper formatting.
"""
),
("user","Question: {question}")
]
)

chain = prompt | llm | StrOutputParser()

# --------------------------
# Sidebar
# --------------------------

with st.sidebar:

    st.title("💻 C++ ChatBot")

    st.markdown("### Powered by")
    st.success("Ollama + Gemma2")

    if st.button("🗑 Clear Chat"):
        st.session_state.messages=[]

    st.markdown("---")

    st.write("""
Examples

• What is Pointer?

• Explain OOP

• Difference between vector and list

• Write Binary Search

• Explain STL
""")

# --------------------------
# Title
# --------------------------

st.title("💻 C++ Programming Assistant")

st.caption("Ask anything about C++")

# --------------------------
# Chat History
# --------------------------

if "messages" not in st.session_state:
    st.session_state.messages=[]

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# --------------------------
# User Input
# --------------------------

user_input = st.chat_input("Ask your C++ question...")

if user_input:

    st.session_state.messages.append(
        {
            "role":"user",
            "content":user_input
        }
    )

    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            response = chain.invoke(
                {"question":user_input}
            )

            st.markdown(response)

    st.session_state.messages.append(
        {
            "role":"assistant",
            "content":response
        }
    )