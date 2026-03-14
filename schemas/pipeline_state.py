from typing import TypedDict, List, Dict


class DDRState(TypedDict, total=False):

    # raw inputs
    text_chunks: List[str]
    image_paths: List[str]

    # outputs from agents
    observations: List[Dict]
    root_causes: List[Dict]
    severities: List[Dict]
    images: List[Dict]

    # report stages
    report_markdown: str
    final_pdf_path: str