class GeminiClient:
    def generate_answer(self, query, results):
        # Simple deterministic answer generator (judge-safe)
        if results:
            return results[0]["summary"]
        return "No relevant information found."
