from langgraph.graph import StateGraph, END
from typing import TypedDict
from agent.llm import call_llm
from agent.tools import *


class AgentState(TypedDict):
    user_input: str
    intent: str
    data: dict
    response: dict


# LLM PARSER (Intent + Extraction)
def llm_parse_node(state: AgentState):

    prompt = f"""
    You are an AI that extracts structured CRM interaction data.

    Return ONLY valid JSON. No explanation.

    🔹 Intent must be one of:
    log, edit, missing, suggest, summarize

    🔹 If intent = log:
    return:
    {{
      "intent": "log",
      "hcp_name": "",
      "interaction_type",
      "products": "",
      "sentiment": "",
      "materials": ""
    }}

    🔹 If intent = edit:
    return:
    {{
      "intent": "edit",
      "field": "<field_to_update>",
      "new_value": "<new_value>"
    }}

    🔹 If intent = missing:
    return:
    {{
      "intent": "missing"
    }}

    🔹 If intent = suggest:
    return:
    {{
      "intent": "suggest"
    }}

    🔹 If intent = summarize:
    return:
    {{
      "intent": "summarize"
    }}

    ------------------------

    User Input:
    {state['user_input']}
    """

    parsed = call_llm(prompt)

    print("\nPARSED OUTPUT:", parsed, "\n")

    # Safe intent handling
    intent = str(parsed.get("intent", "log")).lower()

    allowed_intents = ["log", "edit", "missing", "suggest", "summarize"]

    if intent not in allowed_intents:
        intent = "log"

    state["intent"] = intent
    state["data"] = parsed

    return state


# TOOL ROUTER
def tool_node(state: AgentState):

    intent = state["intent"]
    data = state["data"]

    if intent == "log":
        state["response"] = log_interaction_tool(data)

    elif intent == "edit":
        state["response"] = edit_interaction_tool(data)

    elif intent == "missing":
        state["response"] = detect_missing_tool(data)

    elif intent == "suggest":
        state["response"] = suggest_followup_tool(data)

    elif intent == "summarize":
        state["response"] = summarize_tool(state["user_input"])

    else:
        state["response"] = {
            "action": "error",
            "message": "Unknown intent"
        }

    return state


# BUILD GRAPH
graph = StateGraph(AgentState)

graph.add_node("llm_parse", llm_parse_node)
graph.add_node("tool", tool_node)

graph.set_entry_point("llm_parse")

graph.add_edge("llm_parse", "tool")
graph.add_edge("tool", END)

app = graph.compile()