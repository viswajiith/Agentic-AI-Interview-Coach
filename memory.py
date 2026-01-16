class Memory:
    def __init__(self):
        self.records = []

    def store(self, category, question, score):
        self.records.append({
            "category": category,
            "question": question,
            "score": score
        })

    def average_score(self):
        if not self.records:
            return 0
        return sum(r["score"] for r in self.records) / len(self.records)
