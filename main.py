from dotenv import load_dotenv
from langgraph.graph import StateGraph, START, END
from langchain.chat_models import init_chat_model
from langgraph.graph.message import MessagesState

# Load environment variables
load_dotenv()

# Initialize the LLM
llm = init_chat_model("gemini-2.5-flash", model_provider="google_genai")

# Define the State
class State(MessagesState):
    custom_stuff: str

# Build the Graph
graph_builder = StateGraph(State)

def chatbot(state: State):
    response = llm.invoke(state["messages"])
    return {"messages": [response]}

graph_builder.add_node("chatbot", chatbot)
graph_builder.add_edge(START, "chatbot")
graph_builder.add_edge("chatbot", END)

graph = graph_builder.compile()

if __name__ == "__main__":
    # Test the graph
    result = graph.invoke(
        {
            "messages": [
                {"role": "user", "content": "how are you?"},
            ]
        }
    )
    print(result)
