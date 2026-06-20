from dotenv import load_dotenv
import os
from langchain_core.prompts import PromptTemplate
from langchain_nvidia_ai_endpoints import ChatNVIDIA

class Agent:
    def getAgent():
        model = ChatNVIDIA(
            temperature=0.05,
            model="qwen/qwen3.5-122b-a10b"
        )
        return model
    agent = getAgent()

    
