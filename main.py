from langgraph.graph import StateGraph,START,END
from typing import TypedDict,Annotated,Literal
from pydantic import BaseModel,Field
from langchain_openai import ChatOpenAI
import operator
from medium_post.graphs.builder import build_workflow
from medium_post.state.blog_state import BlogState


def main(query:dict):

    workflow = build_workflow()
    res = workflow.invoke(query)
    print("Title  ",res)

# if __file__=='main':

query = "Help me to understand MCP: Model Context Protocol, its internal working and how to use with agents"
audience = "Beginner"

intial_state = {
'topic': query,
'audience': audience
}

main(intial_state)
# Help me to understand MCP, its internal working and how to use with agents