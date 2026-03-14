import streamlit as st
import tempfile
import os

from workflows.langgraph_pipeline import DDRPipeline
from tools.pdf_parser import PDFParser
from tools.image_extractor import ImageExtractor
from config import Config


st.set_page_config(
    page_title="UrbanRoof DDR Generator",
    layout="wide"
)

st.title("🏢 UrbanRoof AI Diagnostic Report Generator")

st.write(
"""
Upload the **Inspection Report** and **Thermal Report**.
The system will analyze the documents and generate a **Detailed Diagnostic Report (DDR)**.
"""
)

inspection_file = st.file_uploader(
    "Upload Inspection Report (PDF)",
    type=["pdf"]
)

thermal_file = st.file_uploader(
    "Upload Thermal Report (PDF)",
    type=["pdf"]
)

run_button = st.button("Generate DDR Report")


if run_button:

    if inspection_file is None or thermal_file is None:

        st.error("Please upload both PDF files.")
        st.stop()

    st.info("Saving uploaded files...")

    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as f:
        f.write(inspection_file.read())
        inspection_path = f.name

    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as f:
        f.write(thermal_file.read())
        thermal_path = f.name

    st.info("Parsing inspection report...")

    parser = PDFParser(inspection_path)
    chunks = parser.extract_text()

    st.info("Extracting thermal images...")

    extractor = ImageExtractor(thermal_path, Config.IMAGE_OUTPUT)
    images = extractor.extract()

    st.success(f"{len(images)} images extracted")

    st.info("Running AI diagnostic pipeline...")

    state = {
        "text_chunks": chunks,
        "image_paths": images
    }

    pipeline = DDRPipeline().build()

    result = pipeline.invoke(state)

    st.success("Report generated successfully!")

    pdf_path = result["final_pdf_path"]

    st.subheader("Generated Report")

    with open(pdf_path, "rb") as f:

        st.download_button(
            label="Download DDR Report",
            data=f,
            file_name="diagnostic_report.pdf",
            mime="application/pdf"
        )

    st.success(f"Report saved at: {pdf_path}")