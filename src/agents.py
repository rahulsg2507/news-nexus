import operator 
from typing import Annotated,List, TypeDict
from langgraph.graph import StateGraph ,END
from langchain_core.messages import BaseMessage ,HumanMessage, SystemMessage,AIMessage
from langchain_ollama import ChatOllama

class AgentState(TypeDict):
    messages: Annotated[List[BaseMessage],operator.add]

    researcher_data: List[str]
    char_data:List[dict]

def researcher_node(state :AngenState):
   print("\n---(Agent:Researcher) is gathering data---")