import faiss
import numpy as np
import logging


logger = logging.getLogger(__name__)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s"
)


class VectorStore:

    def __init__(self, dim=768):

        logger.info(f"Initializing FAISS vector store (dim={dim})")

        self.index = faiss.IndexFlatL2(dim)
        self.texts = []

    def add(self, embedding, text):

        try:

            vec = np.array([embedding]).astype("float32")

            self.index.add(vec)
            self.texts.append(text)

            logger.info("Vector added to FAISS index")

        except Exception as e:

            logger.error(f"Failed to add vector: {e}")
            raise

    def search(self, embedding, k=3):

        logger.info(f"Performing similarity search (top {k})")

        try:

            vec = np.array([embedding]).astype("float32")

            distances, indices = self.index.search(vec, k)

            results = []

            for i in indices[0]:

                if i < len(self.texts):
                    results.append(self.texts[i])

            logger.info(f"Search completed. Retrieved {len(results)} results")

            return results

        except Exception as e:

            logger.error(f"Vector search failed: {e}")
            raise