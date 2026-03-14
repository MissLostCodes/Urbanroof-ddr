"""
PDF text extraction module.

Responsibilities:
- Extract TEXT only (ignore images)
- Skip empty pages
- Save extracted chunks to JSON for debugging / reuse
"""

import fitz
import logging

from tools.utils import FileUtils
from config import Config


logger = logging.getLogger(__name__)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s"
)


class PDFParser:

    def __init__(self, path: str):

        self.path = path

        logger.info(f"PDFParser initialized with file: {self.path}")


    def extract_text(self):

        """
        Extract text page-by-page from the PDF.

        Images are ignored automatically.

        Returns
        -------
        list[str]
            List of text chunks (one per page)
        """

        logger.info("Starting PDF text extraction")

        try:

            doc = fitz.open(self.path)

            logger.info(f"PDF opened successfully. Total pages: {len(doc)}")

            chunks = []

            for page_number, page in enumerate(doc, start=1):

                logger.info(f"Processing page {page_number}")

                # TEXT ONLY extraction
                text = page.get_text("text")

                # Skip empty pages
                if not text or not text.strip():

                    logger.info(f"Skipping empty page {page_number}")
                    continue

                chunks.append(text)


            logger.info(
                f"PDF text extraction completed successfully. "
                f"Total chunks collected: {len(chunks)}"
            )


            # Ensure extracted directory exists
            FileUtils.ensure_dir("extracted")


            # Save chunks to JSON
            FileUtils.save_json(chunks, Config.TEXT_CHUNKS)

            logger.info(f"Text chunks saved to {Config.TEXT_CHUNKS}")


            return chunks


        except Exception as e:

            logger.error(f"Failed to extract text from PDF: {e}")
            raise