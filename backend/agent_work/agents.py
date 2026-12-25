from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langfuse.langchain import CallbackHandler
from langchain.agents import create_agent

load_dotenv()
langfuse_handler = CallbackHandler()
model = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.1,
    max_tokens=600,
)

agent = create_agent(
    model=model,
    system_prompt='you are an AI that talks with user and respond ther text'
)
config = {
    'configurable':{'thread_id':"1"},
    'callbacks':[langfuse_handler]
}

def agent_call(query):
    response = agent.invoke(
            {
            'messages':[
                ('user', query)
                ]
            }, 
            config = config
        
        )
    return response
