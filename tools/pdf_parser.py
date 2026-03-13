"""
PDF text extraction module.
"""

import fitz
import logging

# configure logger
logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)


class PDFParser:

    def __init__(self, path: str):
        self.path = path
        logger.info(f"PDFParser initialized with file: {self.path}")

    def extract_text(self):
        """
        Extract text page by page.

        Returns:
            list[str] -> text chunks
        """

        logger.info("Starting PDF text extraction")

        try:
            doc = fitz.open(self.path)
            logger.info(f"PDF opened successfully. Total pages: {len(doc)}")

            chunks = []

            for page_number, page in enumerate(doc, start=1):
                logger.info(f"Processing page {page_number}")

                text = page.get_text()
                chunks.append(text)

            logger.info("PDF text extraction completed successfully")

            return chunks

        except Exception as e:
            logger.error(f"Failed to extract text from PDF: {e}")
            raise