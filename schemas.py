from typing import List, str, Dict, Tuple

from pydantic import BaseModel, Field


class Source(BaseModel):
    """Schema for a source used by the agent"""

    url: str = Field(description="The URL of the source")


class AgentResponse(BaseModel):
    """Schema for agent response with answer and sources"""

    # thinking: str = Field(description="The agent's thinking to the query")
    # thought: str = Field(description="The agent's thought to the query")
    # action: str = Field(description="The agent's action to the query")
    # action_input: str = Field(description="The agent's action input to the query")
    answer: str = Field(description="The agent's answer to the query")
    sources: List[Source] = Field(
        default_factory=list, description="List of source used to generate the answer"
    )
