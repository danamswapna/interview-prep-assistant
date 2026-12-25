from src.retriever import build_index, search

collection = build_index()

queries = [
    "Can I change a tuple after creating it?",
    "Why should I split data before scaling?",
    "What if my dataset has empty cells?",
    "Tell me about a time you worked in a team",
]

for query in queries:
    print("\n" + query)
    for entry, score in search(collection, query):
        print(f"  {score}  {entry['id']}")