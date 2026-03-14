import logging

from langchain.agents import create_agent
from langchain_core.messages import HumanMessage

from agents.base_agent import BaseAgent



logger = logging.getLogger(__name__)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s"
)


class ReportAgent(BaseAgent):

    def __init__(self):

        super().__init__()

        logger.info("Initializing ReportAgent")

        self.agent = create_agent(
            model=self.llm,
            tools=[],
            system_prompt="""
You are a professional building inspection consultant preparing a
DETAILED DIAGNOSTIC REPORT (DDR) for a property inspection.

Your task is to convert structured inspection findings into a
client-ready professional report similar to a structural inspection report.

Follow these rules carefully:

1. Use clear, non-technical language suitable for homeowners.
2. Do NOT invent facts not present in the provided data.
3. If any data is missing, explicitly write: "Not Available".
4. Follow the exact report structure below.

REPORT STRUCTURE:

# Detailed Diagnostic Report

## 1. Property Issue Summary
Provide a short overview of the major issues detected.

## 2. Area-Wise Observations
For each area (Bedroom, Bathroom, Balcony, Terrace, External Wall etc):

### Area Name
Observation:
Explain the issue clearly.

Evidence:
Reference the issue based on inspection findings.

Image Evidence:
[IMAGE_PLACEHOLDER_AREA_NAME]

## 3. Probable Root Cause
Explain the underlying causes for each issue.

## 4. Severity Assessment
Classify each issue as:
Low / Medium / High / Critical

Provide reasoning for severity.

## 5. Recommended Actions
Provide repair or remediation steps.

Example:
- Re-grouting tile joints
- Repairing cracks in plaster
- Waterproof coating for exterior wall

## 6. Missing or Unclear Information
List information that was unavailable.

Return the final report strictly in **Markdown format**.
"""
        )

        logger.info("ReportAgent initialized successfully")


    def run(self, state):
        structured_data = {
            "observations": state["observations"],
            "root_causes": state["root_causes"],
            "severities": state["severities"]
        }
        logger.info("Generating inspection report")

        try:

            result = self.agent.invoke({
                "messages": [
                    HumanMessage(
                        content=f"""
INPUT DATA:

{structured_data}

Generate the final Detailed Diagnostic Report.
"""
                    )
                ]
            })

            report = result["messages"][-1].content

            logger.info("Report generated successfully")

            state["report_markdown"] = report

            return state

        except Exception as e:

            logger.error(f"Report generation failed: {e}")
            raise