import os, json, sys
if sys.platform != 'darwin':
    try:
        __import__('pysqlite3')
        sys.modules['sqlite3'] = sys.modules.pop('pysqlite3')
    except ImportError:
        pass

import chromadb
from chromadb.utils import embedding_functions

def get_chroma_client():
    return chromadb.PersistentClient(path="./chroma_db")

def setup_and_populate_db(json_file_path="./data/sports_facts.json"):
    client = get_chroma_client()
    embedding_fn = embedding_functions.DefaultEmbeddingFunction()
    collection = client.get_or_create_collection(name="sports_history", embedding_function=embedding_fn)

    if collection.count() > 0:
        return collection

    os.makedirs(os.path.dirname(json_file_path), exist_ok=True)
    default_facts = [
        {"sport": "Cricket", "fact": "The first official cricket Test match was played in 1877 between Australia and England at the MCG. Australia won by 45 runs."},
        {"sport": "Badminton", "fact": "The Thomas Cup, established in 1948, is the premier international men's team badminton championship. India won its first title in 2022 by defeating Indonesia 3-0."},
        {"sport": "Football", "fact": "The FIFA World Cup was first held in 1930. Uruguay hosted and won the tournament, defeating Argentina 4-2 in the final match in Montevideo."}
    ]
    with open(json_file_path, "w") as f:
        json.dump(default_facts, f, indent=2)

    with open(json_file_path, "r") as f:
        facts_list = json.load(f)

    documents, metadata_list, ids = [], [], []
    for idx, item in enumerate(facts_list):
        documents.append(item["fact"])
        metadata_list.append({"sport": item["sport"]})
        ids.append(f"fact_{idx}")

    collection.add(documents=documents, metadatas=metadata_list, ids=ids)
    return collection

def query_historic_facts(sport, query_text, n_results=2):
    client = get_chroma_client()
    collection = client.get_or_create_collection(name="sports_history", embedding_function=embedding_functions.DefaultEmbeddingFunction())
    results = collection.query(query_texts=[query_text], n_results=n_results, where={"sport": sport})
    return results.get("documents", [[]])[0]