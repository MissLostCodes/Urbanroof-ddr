# import os
# from tools.image_extractor import ImageExtractor
#
#
# def main():
#
#     # Input PDF
#     pdf_path = "Sample Report.pdf"
#
#     # Output folder for extracted images
#     output_dir = "extracted_images"
#
#     # Create output directory if it doesn't exist
#     if not os.path.exists(output_dir):
#         os.makedirs(output_dir)
#
#     print("Starting image extraction test...")
#
#     extractor = ImageExtractor(pdf_path, output_dir)
#
#     image_paths = extractor.extract()
#
#     print("\nExtraction completed!")
#
#     if len(image_paths) == 0:
#         print("No images found in the PDF.")
#     else:
#         print(f"Extracted {len(image_paths)} images:\n")
#
#         for path in image_paths:
#             print(path)
#
#
# if __name__ == "__main__":
#     main()

# from tools.embeddings  import GeminiEmbedder
# from tools.vector_store import VectorStore
#
#
# def main():
#
#     print("Testing VectorStore with Gemini embeddings...\n")
#
#     # Initialize components
#     embedder = GeminiEmbedder()
#     store = VectorStore(dim=768)
#
#     # Sample texts
#     texts = [
#         "Thermal anomaly detected in turbine blade",
#         "Cooling system failure in generator",
#         "Rotor imbalance causing vibration",
#         "Temperature spike in power unit"
#     ]
#
#     print("Generating embeddings and storing vectors...\n")
#
#     # Add embeddings to vector store
#     for text in texts:
#
#         embedding = embedder.embed(text)
#
#         store.add(embedding, text)
#
#         print(f"Stored: {text}")
#
#     # Query
#     query = "Turbine temperature issue"
#
#     print("\nQuery:", query)
#
#     query_embedding = embedder.embed(query)
#
#     results = store.search(query_embedding, k=3)
#
#     print("\nTop Similar Results:\n")
#
#     for r in results:
#         print("-", r)
#
#
# if __name__ == "__main__":
#     main()


from agents.observation_agent import ObservationAgent


def main():

    print("Testing ObservationAgent...\n")

    # Example inspection text
    text_chunks = [
        "The north wall shows severe dampness due to water leakage.",
        "Hairline cracks are visible near the window frame in the living room.",
        "The flooring and paint appear to be in good condition."
    ]

    # Initialize agent
    agent = ObservationAgent()

    # Run analysis
    observations = agent.run(text_chunks)

    print("\nExtracted Observations:\n")

    for obs in observations:
        print(obs)

    print("\nTotal observations:", len(observations))


if __name__ == "__main__":
    main()