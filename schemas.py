from typing import List

from pydantic import BaseModel, Field

from typing_extensions import Annotated, TypedDict


class Source(TypedDict):
    """Schema for a source used by the agent"""

    url: str = Field(description="The URL of the source")


class AgentResponse(TypedDict):
    """Schema for agent response with answer and sources"""

    # thinking: str = Field(description="The agent's thinking to the query")
    # thought: str = Field(description="The agent's thought to the query")
    # action: str = Field(description="The agent's action to the query")
    # action_input: str = Field(description="The agent's action input to the query")
    answer: Annotated[str, ..., "The agent's answer to the query"]
    sources: List[Source] = Field(
        default_factory=list, description="List of source used to generate the answer"
    )
