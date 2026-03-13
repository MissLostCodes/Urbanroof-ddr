"""
Image extraction module.

Extracts embedded images from PDF
and stores them for later linking
in the final report.
"""

import fitz
import os
import logging

logger = logging.getLogger(__name__)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s"
)


class ImageExtractor:

    def __init__(self, pdf_path, output_dir):

        self.pdf_path = pdf_path
        self.output_dir = output_dir

        logger.info(f"ImageExtractor initialized for PDF: {self.pdf_path}")

    def extract(self):

        logger.info("Starting image extraction")

        try:
            doc = fitz.open(self.pdf_path)
            logger.info(f"PDF opened successfully. Total pages: {len(doc)}")

            image_paths = []

            for page_index in range(len(doc)):

                logger.info(f"Scanning page {page_index}")

                page = doc[page_index]
                images = page.get_images()

                logger.info(f"Found {len(images)} images on page {page_index}")

                for img_index, img in enumerate(images):

                    xref = img[0]
                    base_image = doc.extract_image(xref)

                    image_bytes = base_image["image"]

                    filename = f"page{page_index}_{img_index}.png"
                    path = os.path.join(self.output_dir, filename)

                    with open(path, "wb") as f:
                        f.write(image_bytes)

                    logger.info(f"Saved image: {path}")

                    image_paths.append(path)

            logger.info("Image extraction completed")

            return image_paths

        except Exception as e:
            logger.error(f"Image extraction failed: {e}")
            raise