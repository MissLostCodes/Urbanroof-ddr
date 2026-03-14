import logging

from langchain.agents import create_agent
from langchain.agents.structured_output import ProviderStrategy
from langchain_core.messages import HumanMessage

from agents.base_agent import BaseAgent
from schemas.inspection_schema import SeverityAssessment


logger = logging.getLogger(__name__)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s"
)


class SeverityAgent(BaseAgent):

    def __init__(self):

        super().__init__()

        logger.info("Initializing SeverityAgent")

        self.agent = create_agent(
            model=self.llm,
            tools=[],
            response_format=ProviderStrategy(SeverityAssessment),
            system_prompt="""
You are a building risk assessor.

Evaluate the severity of a structural issue.

Severity Levels:
Low
Medium
High
Critical

Rules:
- Use only the provided observation/root cause
- Do NOT invent facts
- Select the most appropriate severity level
"""
        )

        logger.info("SeverityAgent initialized successfully")


    def run(self, state):

        root_causes = state["root_causes"]

        logger.info(f"Assessing severity for {len(root_causes)} issues")

        results = []

        for i, rc in enumerate(root_causes):

            logger.info(f"Evaluating issue {i}")

            try:

                result = self.agent.invoke({
                    "messages": [
                        HumanMessage(
                            content=f"""
Observation / Root Cause:
{rc}

Determine the severity level.
"""
                        )
                    ]
                })

                severity = result["structured_response"]

                results.append(severity.dict())

                logger.info("Severity assessment completed")

            except Exception as e:

                logger.error(f"Severity assessment failed for item {i}: {e}")

        state["severity_assessments"] = results

        logger.info(f"Severity evaluation complete. {len(results)} results generated")

        return state