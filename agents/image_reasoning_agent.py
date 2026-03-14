import logging

from langchain.agents import create_agent
from langchain.agents.structured_output import ProviderStrategy
from langchain_core.messages import HumanMessage

from agents.base_agent import BaseAgent
from schemas.inspection_schema import ImageObservation
from vision.thermal_analyzer import ThermalAnalyzer

logger = logging.getLogger(__name__)


class ImageReasoningAgent(BaseAgent):

    def __init__(self):

        super().__init__()

        self.thermal = ThermalAnalyzer()

        self.agent = create_agent(
            model=self.llm,
            tools=[],
            response_format=ProviderStrategy(ImageObservation),
            system_prompt="""
You analyze building inspection images.

Determine:

1. Which area of the building is visible
2. What issue is visible

The "area" must be one of:

Bathroom
Bedroom
Balcony
Terrace
External Wall
Hall
Passage
Staircase
Unknown
"""
        )


    def run(self, state):

        logger.info("Starting image reasoning")

        image_paths = state["image_paths"]

        results = []

        for img in image_paths:

            logger.info(f"Analyzing image: {img}")

            # -------- Thermal analysis --------
            thermal_result = self.thermal.analyze(img)

            # -------- LLM vision reasoning --------
            llm_result = self.agent.invoke({
                "messages": [
                    HumanMessage(
                        content=[
                            {"type": "text", "text": "Analyze this inspection image."},
                            {"type": "image_url", "image_url": img}
                        ]
                    )
                ]
            })

            vision = llm_result["structured_response"]

            metadata = {

                "image_path": img,
                "area": vision.area,
                "description": vision.description,
                "thermal_anomaly": thermal_result["thermal_anomaly"]

            }

            results.append(metadata)

            logger.info(f"Metadata created for {img}")

        state["images"] = results

        logger.info(f"Image reasoning complete. {len(results)} images processed")

        return state