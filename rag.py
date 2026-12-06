import os
from dotenv import load_dotenv
from astrapy import DataAPIClient
from sentence_transformers import SentenceTransformer

load_dotenv()

ENDPOINT = os.getenv("ASTRA_DB_API_ENDPOINT")
TOKEN = os.getenv("ASTRA_DB_APPLICATION_TOKEN")

def main():
    client = DataAPIClient(TOKEN)
    db = client.get_database_by_api_endpoint(ENDPOINT)
    collection = db.get_collection("course_docs")

    print("Loading embedding model...")
    model = SentenceTransformer("all-MiniLM-L6-v2")

    while True:
        question = input("\nEnter your question (or type 'exit' to quit): ").strip()
        if question.lower() == "exit":
            break
        if not question:
            continue

        question_vector = model.encode(question).tolist()
        results = collection.find(
            {},
            sort={"$vector": question_vector},
            limit=3
        )

        print("\n--- Top 3 Retrieved Chunks ---")
        for i, doc in enumerate(results, start=1):
            print(f"\n[{i}] Source: {doc.get('source')}")
            print(f"Text: {doc.get('text')}")

if __name__ == "__main__":
    main()