"""
Image extraction module.

Extracts embedded images from PDF
and stores them for later linking
in the final report.
"""

import fitz
import os
import logging
from tools.utils import FileUtils

logger = logging.getLogger(__name__)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s"
)


class ImageExtractor:

    def __init__(self, pdf_path, output_dir):

        self.pdf_path = pdf_path
        self.output_dir = output_dir

        # Ensure directory exists
        FileUtils.ensure_dir(self.output_dir)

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

                # use full=True to get detailed image info
                images = page.get_images(full=True)

                logger.info(f"Found {len(images)} images on page {page_index}")

                for img_index, img in enumerate(images):

                    xref = img[0]

                    base_image = doc.extract_image(xref)

                    # --- FILTER SMALL ARTIFACT IMAGES ---
                    width = base_image["width"]
                    height = base_image["height"]

                    if width < 200 or height < 200:
                        continue
                    # -----------------------------------

                    # Skip very small artifacts
                    if width < 400 or height < 400:
                        continue


                    image_bytes = base_image["image"]
                    # Skip tiny file sizes
                    if len(image_bytes) < 20000:
                        continue
                    filename = f"page{page_index}_{img_index}.png"
                    path = os.path.join(self.output_dir, filename)

                    with open(path, "wb") as f:
                        f.write(image_bytes)

                    # if len(image_paths) >= 10:     #   FREE TIER PROBLEM
                    #     break

                    logger.info(f"Saved image: {path}")

                    image_paths.append(path)

            logger.info(
                f"Image extraction completed. "
                f"Total images saved: {len(image_paths)}"
            )

            return image_paths

        except Exception as e:

            logger.error(f"Image extraction failed: {e}")
            raise