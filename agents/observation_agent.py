import logging
from agents.base_agent import BaseAgent


logger = logging.getLogger(__name__)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s"
)


class ObservationAgent(BaseAgent):

    def run(self, text_chunks):

        logger.info("Starting observation extraction")

        observations = []

        for i, chunk in enumerate(text_chunks):

            logger.info(f"Processing chunk {i}")

            chunk_lower = chunk.lower()

            if "damp" in chunk_lower:

                logger.info("Dampness detected")

                observations.append({
                    "area": "Wall",
                    "problem": "Dampness detected",
                    "evidence": chunk[:200]
                })

            if "crack" in chunk_lower:

                logger.info("Crack detected")

                observations.append({
                    "area": "Structure",
                    "problem": "Cracks observed",
                    "evidence": chunk[:200]
                })

        logger.info(f"Observation extraction complete. Found {len(observations)} issues")

        return observations