# AI Student Study Agent – Memory and RAG – Ask Questions About Study PDFs

**Notebook:** `day_5.ipynb`
**Project:** AI Student Study Agent

## What this notebook does
Build a retrieval-augmented generation pipeline that extracts a student PDF, chunks it, embeds it, retrieves relevant passages, and answers from those passages.

## Concepts covered
- PDF text extraction with PyMuPDF
- Chunking with overlap
- Sentence-transformer embeddings
- FAISS vector similarity search
- Grounded answers from retrieved context

## Notebook flow
1. Install PDF and vector search packages
2. Upload a study PDF
3. Extract and split text
4. Build a FAISS index
5. Ask questions grounded in the uploaded document

## Requirements
- Python 3 / Google Colab
- Groq API key saved privately as `GROQ_API_KEY` (Colab Secrets or local `.env`)
- Install the packages shown in the first notebook cell

## How to run
1. Open the notebook in Google Colab or Jupyter.
2. Add your Groq API key securely; never paste it into a public notebook.
3. Run cells from top to bottom.
4. Try the example prompts and inspect the output.

This notebook uses Google Colab file upload. For scanned PDFs, OCR may be needed; this starter notebook extracts embedded text only.