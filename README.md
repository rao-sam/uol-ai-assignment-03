\# RAG Assignment 03

Document ingestion and similarity retrieval using Astra DB and `all-MiniLM-L6-v2`.



\## How to Run

1\. Install dependencies: `pip install -r requirements.txt`

2\. Add your Astra DB credentials to `.env` (using `.env.example` as a guide).

3\. Run `python ingest.py` to upload document chunks to Astra DB.

4\. Run `python rag.py` to query the stored vectors and retrieve the top 3 matching chunks.

