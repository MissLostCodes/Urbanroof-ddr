import logging

from langgraph.graph import StateGraph, END

from schemas.pipeline_state import DDRState

from agents.observation_agent import ObservationAgent
from agents.rootcause_agent import RootCauseAgent
from agents.severity_agent import SeverityAgent
from agents.image_reasoning_agent import ImageReasoningAgent
from agents.report_agent import ReportAgent
from agents.report_renderer_agent import ReportRendererAgent


# Configure logger
logger = logging.getLogger(__name__)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s"
)


class DDRPipeline:

    def __init__(self):

        logger.info("Initializing DDRPipeline")

        self.observe = ObservationAgent()
        self.root = RootCauseAgent()
        self.severity = SeverityAgent()
        self.image = ImageReasoningAgent()
        self.report = ReportAgent()
        self.render = ReportRendererAgent()

        logger.info("All agents initialized successfully")


    def build(self):

        logger.info("Building LangGraph workflow")

        graph = StateGraph(DDRState)

        # Register nodes
        logger.info("Registering nodes")

        graph.add_node("observe", self.observe.run)
        graph.add_node("rootcause", self.root.run)
        graph.add_node("severity", self.severity.run)
        graph.add_node("image_reasoning", self.image.run)
        graph.add_node("report", self.report.run)
        graph.add_node("render", self.render.run)

        # Entry point
        logger.info("Setting entry point: observe")

        graph.set_entry_point("observe")

        # Text analysis branch
        logger.info("Creating text-analysis branch")

        graph.add_edge("observe", "rootcause")
        graph.add_edge("rootcause", "severity")

        # Parallel image branch
        logger.info("Creating image-analysis branch")

        graph.add_edge("observe", "image_reasoning")

        # Merge branches
        logger.info("Merging branches before report generation")

        graph.add_edge("severity", "report")
        graph.add_edge("image_reasoning", "report")

        # Final rendering
        logger.info("Adding report rendering step")

        graph.add_edge("report", "render")
        graph.add_edge("render", END)

        logger.info("Compiling LangGraph workflow")

        compiled_graph = graph.compile()

        logger.info("LangGraph pipeline ready")

        return compiled_graph