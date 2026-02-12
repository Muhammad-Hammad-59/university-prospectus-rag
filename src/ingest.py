from docling.document_converter import DocumentConverter
from langchain_text_splitters import MarkdownHeaderTextSplitter
from langchain_text_splitters import RecursiveCharacterTextSplitter

headers_to_split_on = [
    ("#", "Header 1"),
    ("##", "Header 2"),
    ("###", "Header 3"),
]


def parse_document(file_path):
    converter = DocumentConverter()
    result = converter.convert(file_path)
    return result.document.export_to_markdown()


def chunk_document(markdown_text):
    splitter = MarkdownHeaderTextSplitter(
        headers_to_split_on=headers_to_split_on,
        strip_headers=False,
    )

    docs = splitter.split_text(markdown_text)

    final_docs = []
    for doc in docs:
        if len(doc.page_content) > 3000:
            sub_splitter = RecursiveCharacterTextSplitter(
                chunk_size=2000,
                chunk_overlap=200,
                separators=["\n\n", "\n", "|", ". ", " "],
                keep_separator=True

            )
            final_docs.extend(sub_splitter.split_documents([doc]))
        else:
            final_docs.append(doc)

    for doc in final_docs:
        # Extract headers from metadata to build breadcrumb string
        levels = [doc.metadata.get(h[1]) for h in headers_to_split_on if h[1] in doc.metadata]
        
        # Join valid headers (e.g., "Admission > Open Merit")
        breadcrumb = " > ".join(filter(None, levels))
        
        # Add to metadata for the LLM to use
        doc.metadata["breadcrumb"] = breadcrumb
    
    return final_docs
