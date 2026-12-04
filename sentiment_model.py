import csv
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline


class SentimentAnalyzer:
    """Train a small text classifier from the bundled review dataset."""

    def __init__(self, dataset_path: Path):
        self.pipeline = Pipeline(
            [
                ("tfidf", TfidfVectorizer(ngram_range=(1, 2), stop_words="english")),
                ("classifier", LogisticRegression(max_iter=1000, random_state=42)),
            ]
        )
        reviews, labels = self._load_dataset(dataset_path)
        self.pipeline.fit(reviews, labels)

    @staticmethod
    def _load_dataset(dataset_path: Path) -> tuple[list[str], list[str]]:
        with dataset_path.open(encoding="utf-8", newline="") as dataset:
            rows = list(csv.DictReader(dataset))
        if not rows:
            raise ValueError(f"No training reviews found in {dataset_path}")
        return [row["review"] for row in rows], [row["sentiment"] for row in rows]

    def predict(self, review: str) -> dict[str, str | float]:
        probabilities = self.pipeline.predict_proba([review])[0]
        classes = self.pipeline.named_steps["classifier"].classes_
        best_index = probabilities.argmax()
        return {
            "sentiment": str(classes[best_index]),
            "confidence": round(float(probabilities[best_index]) * 100, 1),
        }