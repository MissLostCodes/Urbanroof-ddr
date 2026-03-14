# not in use in current pipeline -- kept for future use
from google import genai
from google.genai import types
import logging
from config import Config


logger = logging.getLogger(__name__)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s"
)


class GeminiEmbedder:

    def __init__(self):

        logger.info("Initializing Gemini Embedder")

        try:
            self.client = genai.Client(api_key=Config.GEMINI_API_KEY)
            logger.info("Gemini client initialized successfully")

        except Exception as e:
            logger.error(f"Failed to initialize Gemini client: {e}")
            raise


    def embed(self, text: str):

        logger.info("Generating embedding")

        try:

            result = self.client.models.embed_content(
                model=Config.EMBEDDING_MODEL,
                contents=text,
                config=types.EmbedContentConfig(
                    task_type="SEMANTIC_SIMILARITY",
                    output_dimensionality=768
                )
            )

            embedding = result.embeddings[0].values

            logger.info(f"Embedding generated successfully (length={len(embedding)})")

            return embedding

        except Exception as e:

            logger.error(f"Embedding generation failed: {e}")
            raise