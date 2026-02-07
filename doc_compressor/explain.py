class ExplainabilityModule:
    def generate_explainability_report(self, query, answer, results):
        return {
            "answer": answer,
            "evidence_nodes": [
                {
                    "chunk_id": r["chunk_id"],
                    "excerpt": r["summary"][:300]
                } for r in results
            ]
        }

    def visualize_evidence(self):
        # Dummy placeholder for matplotlib hook
        import matplotlib.pyplot as plt
        fig, ax = plt.subplots()
        ax.text(0.1, 0.5, "Traceability graph placeholder")
        ax.axis("off")
        return fig
