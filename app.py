import streamlit as st
from langchain_groq import ChatGroq
from langchain_classic.chains import LLMChain
from langchain_classic.chains.llm_math.base import LLMMathChain
from langchain_classic.prompts import PromptTemplate
from langchain_community.utilities import WikipediaAPIWrapper
from langchain_classic.agents.agent_types import AgentType
from langchain_classic.agents import Tool,initialize_agent
from langchain_classic.callbacks import StreamlitCallbackHandler

## Set up the streamlit app
st.set_page_config(page_title="Text to math problem solver and Data search assisstant",page_icon="⚡")
st.title("Text to math problem solver using Google Gemma 2")

groq_api_key  = st.sidebar.text_input(label="Groq API Key",type="password")

if not groq_api_key:
    st.info("Please enter the groq api key")
    st.stop()

llm = ChatGroq(model="llama-3.1-8b-instant",groq_api_key=groq_api_key)

## Initializing the tools
wikipedia_wrapper = WikipediaAPIWrapper()
wikipedia_tool = Tool(
    name = "Wikipedia",
    func = wikipedia_wrapper.run,
    description="A tool for searching the internet to find the various information on the topic mentioned"
)

## Initialize the math tool

## This LLMMathChain is interacting with our llm for performing the math problems
math_chain = LLMMathChain.from_llm(llm=llm)
calculator = Tool(
    name="Calculator",
    func=math_chain.run,
    description="A tool for answering math related questions. Only input mathematical expression needs to be provided"
)


prompt = """
You are a agent tasked for solving user mathematical question. 
Logically arrive at the solution and provide the detail explnantion 
and display it point wise for the question below:
Qustion: {question}
Answer:
"""

prompt_template  = PromptTemplate(
    input_variables=["question"],
    template=prompt
)

## Combine all the tools into chain
chain = LLMChain(llm=llm,prompt=prompt_template)

reasoning_tool = Tool(
    name="Reasoning tool",
    func=chain.run,
    description="A tools for answering logic-based and reasoning questions"
)

## Initialize the agents
assisstant_agent = initialize_agent(
    tools = [wikipedia_tool,calculator,reasoning_tool],
    llm = llm,
    agent = AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    verobose = False,
    handle_parsing_errors = True
)

if "messages" not in st.session_state:
    st.session_state["messages"] = [
        {
            "role":"assisstant","content":"Hey, I'm a Math chatbot who can answer all your math questoins"
        }
    ]

for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg['content'])


## Lets start the interaction
user_input = st.text_area("Enter your question: What is 2+2?")
if st.button("Find my answer"):
    if user_input:
        with st.spinner("Genrate response...."):
            st.session_state.messages.append({"role":"user","content":user_input})
            st.chat_message("user").write(user_input)

            st_cb = StreamlitCallbackHandler(st.container(),expand_new_thoughts=False)
            response = assisstant_agent.run(st.session_state.messages,callbacks=[st_cb])

            st.session_state.messages.append({"role":"assisstant","content":response})
            st.write("### Response:")
            st.success(response)
else:
    st.warning("Please enter the question")




