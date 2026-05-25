from langgraph.graph import StateGraph,START,END
from typing import TypedDict,Annotated,Literal
from pydantic import BaseModel,Field
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os
load_dotenv()

from pydantic import BaseModel
from typing import List

#v pydantic for  planner 
class Section(BaseModel):
    title: str
    description: str


class PlannerOutput(BaseModel):

    sections: List[Section]


# Pydantic for research agent
    


class Concept(BaseModel):

    name: str = Field(
        ...,
        description="Name of the concept"
    )

    explanation: str = Field(
        ...,
        description="Simple explanation of the concept"
    )


class TechnicalPoint(BaseModel):

    point: str = Field(
        ...,
        description="Important technical point"
    )

    importance: str = Field(
        ...,
        description="Why this technical point matters"
    )


class Example(BaseModel):

    title: str = Field(
        ...,
        description="Short example title"
    )

    explanation: str = Field(
        ...,
        description="Example explanation"
    )


class ResearchOutput(BaseModel):

    concepts: List[Concept] = Field(
        default_factory=list
    )

    technical_points: List[TechnicalPoint] = Field(
        default_factory=list
    )

    examples: List[Example] = Field(
        default_factory=list
    )

    references: List[str] = Field(
        default_factory=list
    )

_OPENAI_KEY = os.environ.get('OPENAI_KEY','')
_MODEL_NAME = os.environ.get('MODEL_NAME','')

def model_client():
    model = ChatOpenAI(model=_MODEL_NAME,api_key=_OPENAI_KEY)
    return model

def model_client_planner():

    model = ChatOpenAI(model=_MODEL_NAME,api_key=_OPENAI_KEY)
    structure_model = model.with_structured_output(PlannerOutput)

    return structure_model


def model_client_research():

    model = ChatOpenAI(model=_MODEL_NAME,api_key=_OPENAI_KEY)
    structure_model = model.with_structured_output(ResearchOutput)

    return structure_model