import logging

from langchain.agents import create_agent
from langchain.agents.structured_output import ProviderStrategy
from langchain_core.messages import HumanMessage

from agents.base_agent import BaseAgent
from schemas.inspection_schema import RootCause


logger = logging.getLogger(__name__)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s"
)


class RootCauseAgent(BaseAgent):

    def __init__(self):

        super().__init__()

        logger.info("Initializing RootCauseAgent")

        self.agent = create_agent(
            model=self.llm,
            tools=[],
            response_format=ProviderStrategy(RootCause),
            system_prompt="""
You are a structural diagnostics expert.

Determine the probable root cause for the given observation from a building inspection report. 

Rules:
- Base reasoning strictly on the observation provided
- Do NOT invent additional evidence
- Provide the most probable technical cause
"""
        )

        logger.info("RootCauseAgent initialized successfully")


    def run(self, state):
        observations = state["observations"]
        logger.info(f"Running root cause analysis for {len(observations)} observations")

        results = []

        for i, obs in enumerate(observations):

            logger.info(f"Analyzing observation {i}")

            try:

                result = self.agent.invoke({
                    "messages": [
                        HumanMessage(
                            content=f"Observation:\n{obs}"
                        )
                    ]
                })

                root_cause = result["structured_response"]

                results.append(root_cause.dict())

                logger.info("Root cause extracted successfully")

            except Exception as e:

                logger.error(f"Failed to analyze observation {i}: {e}")
        state["root_causes"] = results
        logger.info(f"Root cause analysis complete. {len(results)} results generated")

        return state