from langgraph.graph import StateGraph,START,END
from typing import TypedDict,Annotated,Literal
from pydantic import BaseModel,Field
from langchain_openai import ChatOpenAI
import operator
from medium_post.llm_services import ResearchOutput,Section

def merge_dicts(a: dict, b: dict):
    return {**a, **b}


class BlogState(TypedDict):
    
        # User Inputs
    topic: str
    audience: str

    # Planning
    title: str
    summary: str
    sections: Annotated[list[Section],operator.add]

    # Processing
    current_section: str
    current_section_index: int
    titles_done: Annotated[list[str],operator.add]
    section_content: Annotated[dict[str, ResearchOutput], merge_dicts]

    # Generated content
    # section_content: Annotated[dict[str, ResearchOutput],operator.add ]

    # Support data
    examples: dict[str, str]
    diagrams: dict[str, str]
    references: dict[str, list[str]]

    # Review
    feedback: dict[str, str]
    approved_sections: list[str]

    # Final Output
    final_blog: Annotated[list[str],operator.add]