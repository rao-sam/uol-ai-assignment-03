import os
from dotenv import load_dotenv
from astrapy import DataAPIClient
from sentence_transformers import SentenceTransformer

load_dotenv()

ENDPOINT = os.getenv("ASTRA_DB_API_ENDPOINT")
TOKEN = os.getenv("ASTRA_DB_APPLICATION_TOKEN")

def chunk_text(text, chunk_size=150, overlap=20):
    words = text.split()
    chunks = []
    step = chunk_size - overlap
    for i in range(0, len(words), step):
        chunk = " ".join(words[i:i + chunk_size])
        if chunk:
            chunks.append(chunk)
    return chunks

def main():
    client = DataAPIClient(TOKEN)
    db = client.get_database_by_api_endpoint(ENDPOINT)
    collection = db.get_collection("course_docs")

    print("Loading embedding model...")
    model = SentenceTransformer("all-MiniLM-L6-v2")

    data_folder = "data"
    for filename in os.listdir(data_folder):
        if filename.endswith(".txt"):
            filepath = os.path.join(data_folder, filename)
            with open(filepath, "r", encoding="utf-8") as f:
                text = f.read()

            # Remove old records from the same file to prevent duplicates
            collection.delete_many({"source": filename})

            chunks = chunk_text(text)
            for chunk in chunks:
                vector = model.encode(chunk).tolist()
                collection.insert_one({
                    "text": chunk,
                    "source": filename,
                    "$vector": vector
                })
            print(f"Ingested {len(chunks)} chunk(s) from {filename}")

    print("Ingestion complete!")

if __name__ == "__main__":
    main()