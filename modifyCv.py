# import pymupdf

# # Open PDF document
# doc = pymupdf.open("D:\job_search\Resume_1.pdf")

# # Extract text from all pages
# for page in doc:
#     text = page.get_text()
#     print(text)

# # Extract tables (requires PyMuPDF 1.23.0+)
# tables = page.find_tables()
# for table in tables:
#     print(table.extract())

from langchain.document_loaders import PyPDFLoader

def load_pdf(path: str):
    loader = PyPDFLoader(path)
    return loader.load()  # Returns a list of Document objects

print(load_pdf("D:/job_search/Resume_1.pdf"))