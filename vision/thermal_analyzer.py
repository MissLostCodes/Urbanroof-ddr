import cv2
import numpy as np
import logging


logger = logging.getLogger(__name__)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s"
)


class ThermalAnalyzer:

    def analyze(self, image_path):

        logger.info(f"Starting thermal analysis for image: {image_path}")

        try:

            img = cv2.imread(image_path)

            if img is None:
                logger.error("Failed to load image")
                raise ValueError(f"Image not found or unreadable: {image_path}")

            logger.info("Image loaded successfully")

            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

            logger.info("Converted image to grayscale")

            avg_temp_proxy = np.mean(gray)

            logger.info(f"Average intensity (temperature proxy): {avg_temp_proxy}")

            result = {}

            if avg_temp_proxy > 160:

                result["thermal_anomaly"] = "High Heat Region"
                logger.info("Detected High Heat Region")

            elif avg_temp_proxy < 80:

                result["thermal_anomaly"] = "Cold Moisture Region"
                logger.info("Detected Cold Moisture Region")

            else:

                result["thermal_anomaly"] = "Normal"
                logger.info("Thermal condition is Normal")

            result["image"] = image_path

            logger.info("Thermal analysis completed successfully")

            return result

        except Exception as e:

            logger.error(f"Thermal analysis failed: {e}")
            raise