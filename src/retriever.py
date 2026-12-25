from src.question_bank import load_bank

MIN_SCORE = 0.25


def build_index(entries=None):
    import chromadb  # loaded only when first needed, so the page appears sooner

    entries = entries or load_bank()
    client = chromadb.EphemeralClient()
    collection = client.get_or_create_collection(
        "question_bank", configuration={"hnsw": {"space": "cosine"}}
    )
    collection.upsert(
        ids=[e["id"] for e in entries],
        documents=[f"{e['question']} {e['explanation']}" for e in entries],
        metadatas=entries,
    )
    return collection


def search(collection, query, count=2):
    found = collection.query(query_texts=[query], n_results=count)
    return [
        (entry, round(1 - distance, 2))
        for entry, distance in zip(found["metadatas"][0], found["distances"][0])
    ]


def best_match(collection, query):
    entry, score = search(collection, query, count=1)[0]
    return entry if score >= MIN_SCORE else None