from langchain.tools import tool
from utils.openai_client import openai_chat_completion   # ← Only this changed

##* Step-2: This is the Second step in the code written order

##^ If we use @tool, Agents will be picking/discover
##^ (either it might be LangChain/Graph/Llama Index/Crewai) the code below, otherwise NO
##^ Agents needs tools and they are one of the components which Agents contain
@tool
def ai_diagnos(symptom_description: str) -> str:
    ##^ If any of the function to be converted to a tool, we should mention docstring
    ##^ Then also Agents understands it is a tool, not a Function
    """Use OpenAI model to diagnose suggestion based on symptoms given by the users."""
    messages = [
        {"role": "user", "content": f"A patient reports: {symptom_description}. What are the possible diagnoses and steps to take?"}
    ]
    return openai_chat_completion(messages)
###*============================================================
##!Example:
'''
@tool
def add(a,b):
    return a+b
'''