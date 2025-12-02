from dotenv import load_dotenv
from langgraph.graph import StateGraph, START, END
from langchain.chat_models import init_chat_model
from langgraph.graph.message import MessagesState
from langgraph.prebuilt import ToolNode, tools_condition
from langchain_core.tools import tool

# Load environment variables
load_dotenv()

# Initialize the LLM
llm = init_chat_model("gemini-2.5-flash", model_provider="google_genai")

# Define Tool
@tool
def get_weather(city: str):
    """Gets weather in city"""
    return f"The weather in {city} is sunny."

# Bind tools to LLM
llm_with_tools = llm.bind_tools(tools=[get_weather])

# Define the State
class State(MessagesState):
    custom_stuff: str

# Build the Graph
graph_builder = StateGraph(State)

def chatbot(state: State):
    response = llm_with_tools.invoke(state["messages"])
    return {"messages": [response]}

tool_node = ToolNode(tools=[get_weather])

graph_builder.add_node("chatbot", chatbot)
graph_builder.add_node("tools", tool_node)

graph_builder.add_edge(START, "chatbot")
graph_builder.add_conditional_edges("chatbot", tools_condition)
graph_builder.add_edge("tools", "chatbot")

graph = graph_builder.compile()

if __name__ == "__main__":
    # Test the graph
    result = graph.invoke(
        {
            "messages": [
                {"role": "user", "content": "what is the weather in machupichu"},
            ]
        }
    )
    print(result)
