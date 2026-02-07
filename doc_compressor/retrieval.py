class Store:
    def __init__(self, compressed_output):
        self.data = compressed_output["compressed_output"]["section_summaries"]

    def search(self, query, top_k=5):
        results = []
        for idx, sec in enumerate(self.data):
            if any(word.lower() in sec["summary"].lower() for word in query.split()):
                results.append({
                    "chunk_id": idx + 1,
                    "summary": sec["summary"],
                    "source": sec.get("source", "unknown")
                })
        return results[:top_k]


# singleton-style store (used by Streamlit)
store = None
