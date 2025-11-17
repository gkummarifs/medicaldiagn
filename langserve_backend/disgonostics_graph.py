# from typing import TypedDict ##^WRONG
from typing_extensions import TypedDict ##^ CORRECT

from langgraph.graph import StateGraph,END
from langchain_core.runnables import RunnableLambda
from tools.diagnosis_tool import ai_diagnos
from tools.symptom_checker import check_symptom

'''

✅ Two-Statement Definition (Perfect for LangGraph)

1️⃣ In LangGraph, “defining in a Pydantic way” means modeling all graph state, node inputs, and 
outputs using Pydantic BaseModel classes so the structure, types, 
and validation are guaranteed before execution.
2️⃣ This ensures that every step in your agent graph receives clean, 
validated data and returns a predictable schema, making the whole LangGraph pipeline type-safe, 
inspectable, debuggable, and orchestratable.
🔥 Bonus: 10-Second Explanation (If interviewer asks “Explain more”)

LangGraph uses Pydantic models as the contract for each node in the graph.
This makes state updates, tool inputs, and LLM outputs deterministic 
and validated — preventing type errors and making multi-agent systems stable and production-ready.

'''
class DiagnosticState(TypedDict):
    input:str
    symptom_area : str
    diagnosis: str
    
def build_graph():
    graph = StateGraph(DiagnosticState)
    
    def symptom_step(state):
        return {
                "input":state["input"],
                "symptom_area" : check_symptom.invoke(state["input"]),
                "diagnosis": state.get("diagnosis","")
        }
    
    ##^ Creation of one node - symptomcheck for symptoms"
    
    graph.add_node("symptomcheck",RunnableLambda(symptom_step))
    
    
    def diagnosis_step(state):
        return {
                "input":state["input"],
                "symptom_area" : state['symptom_area'],
                "diagnosis":ai_diagnos.invoke(state['input'])
        }
        
    ##^ Creation of another node - Aidiagnosis for diagnosis"   
    graph.add_node("Aidiagnosis" , RunnableLambda(diagnosis_step))
    
    #^ Start from symptomcheck as a starting point/entry point
    graph.set_entry_point("symptomcheck")
    graph.add_edge("symptomcheck","Aidiagnosis")
    graph.add_edge("Aidiagnosis",END)
    
    ##^ Returning the entire Grah using graph.compile()
    return graph.compile()

