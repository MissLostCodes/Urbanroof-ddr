import logging

from langchain.agents import create_agent
from langchain.agents.structured_output import ProviderStrategy
from langchain_core.messages import HumanMessage

from agents.base_agent import BaseAgent
from schemas.inspection_schema import Observation


logger = logging.getLogger(__name__)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s"
)


class ObservationAgent(BaseAgent):

    def __init__(self):

        super().__init__()

        logger.info("Initializing ObservationAgent")

        # Structured output agent
        self.agent = create_agent(
            model=self.llm,
            tools=[],
            response_format=ProviderStrategy(Observation),
            system_prompt="""
You are a building inspection expert.

Extract observations from a building inspection report.

Each observation must include:
- area
- problem
- evidence

Allowed values for "area":

Bathroom
Bedroom
Balcony
Terrace
External Wall
Hall
Passage
Staircase
Unknown

Rules:
- Do NOT invent facts
- Use only information from the report
- Extract only clear structural observations
"""
        )

        logger.info("ObservationAgent initialized successfully")


    def run(self, state):

        text_chunks = state["text_chunks"]

        logger.info(f"Processing {len(text_chunks)} text chunks")

        try:

            # Join chunks into a single inspection document
            report_text = "\n\n".join(text_chunks[:10])

            logger.info("Sending full report to LLM for observation extraction")

            result = self.agent.invoke({
                "messages": [
                    HumanMessage(
                        content=f"""
Extract building observations from the following inspection report.

Inspection Report:

{report_text}
"""
                    )
                ]
            })

            structured = result["structured_response"]

            # ObservationList schema returns observations list
            observations = structured.observations

            # store into pipeline state
            state["observations"] = observations

            logger.info(
                f"Observation extraction completed. "
                f"{len(observations)} observations found."
            )

            return state

        except Exception as e:

            logger.error(f"Observation extraction failed: {e}")
            raise