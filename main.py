import sqlite3
from dotenv import load_dotenv
from langgraph.graph import StateGraph, START, END
from langchain.chat_models import init_chat_model
from langgraph.graph.message import MessagesState
from langgraph.prebuilt import ToolNode, tools_condition
from langchain_core.tools import tool
from langgraph.checkpoint.sqlite import SqliteSaver

# Load environment variables
load_dotenv()

# Initialize the LLM
llm = init_chat_model("gemini-2.5-flash", model_provider="google_genai")

# Initialize SQLite connection
conn = sqlite3.connect("memory.db", check_same_thread=False)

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

# Compile with checkpointer
graph = graph_builder.compile(checkpointer=SqliteSaver(conn))

if __name__ == "__main__":
    # Test the graph with memory
    config = {"configurable": {"thread_id": "1"}}
    
    # First turn
    print("--- First Turn ---")
    result1 = graph.invoke(
        {
            "messages": [
                {"role": "user", "content": "Hi, I'm Nam."},
            ]
        },
        config=config
    )
    print(result1)

    # Second turn (should remember name)
    print("\n--- Second Turn ---")
    result2 = graph.invoke(
        {
            "messages": [
                {"role": "user", "content": "What is my name?"},
            ]
        },
        config=config
    )
    print(result2)
