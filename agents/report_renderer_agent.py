import logging
import markdown
from weasyprint import HTML

from agents.base_agent import BaseAgent
from config import Config

logger = logging.getLogger(__name__)


class ReportRendererAgent(BaseAgent):

    """
    Responsible for:
    - injecting images into markdown
    - converting markdown → html
    - converting html → pdf
    """

    def run(self, state):

        logger.info("Starting report rendering")

        report_markdown = state["report_markdown"]
        images = state["images"]

        # Inject images
        rendered_markdown = self.inject_images(report_markdown, images)

        # Convert markdown → HTML
        html = markdown.markdown(rendered_markdown)

        # Convert HTML → PDF
        pdf_path = Config.OUTPUT_PDF

        HTML(string=html).write_pdf(pdf_path)

        logger.info(f"Final PDF generated at {pdf_path}")

        state["final_pdf_path"] = pdf_path

        return state


    def inject_images(self, report, images):

        logger.info("Injecting images into report")

        for img in images:

            area = img["area"].upper().replace(" ", "_")

            placeholder = f"[IMAGE_PLACEHOLDER_{area}]"

            markdown_image = f"""
![{img['description']}]({img['image_path']})

Thermal Analysis: {img['thermal_anomaly']}
"""

            report = report.replace(placeholder, markdown_image)

        return report