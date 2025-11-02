from langchain.callbacks.base import BaseCallbackHandler
from typing import Dict, Any, List
from langchain.schema import LLMResult


class AgentCallBackHandler(BaseCallbackHandler):

    def on_llm_start(
        self, serialized: Dict[str, Any], prompts: List[str], **Kwargs: Any
    ) -> Any:
        print(f"******Prompt to LLM was:******\n{prompts[0]}")
        print("*************")

    def on_llm_end(self, response: LLMResult, **kwargs: Any) -> Any:
        print(f"*******LLM Response:*****\n{response.generations[0][0].text}")
        print("*************")
