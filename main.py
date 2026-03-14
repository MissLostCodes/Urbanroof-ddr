from workflows.langgraph_pipeline import DDRPipeline
from tools.pdf_parser import PDFParser
from tools.image_extractor import ImageExtractor
from config import Config


parser = PDFParser(Config.INSPECTION_REPORT)
chunks = parser.extract_text()

extractor = ImageExtractor(Config.THERMAL_REPORT, Config.IMAGE_OUTPUT)
images = extractor.extract()

state = {
    "text_chunks": chunks,
    "image_paths": images
}

pipeline = DDRPipeline().build()

result = pipeline.invoke(state)

print("Final PDF:", result["final_pdf_path"])