from pathlib import Path

from sentiment_model import SentimentAnalyzer


if __name__ == "__main__":
    dataset = Path(__file__).resolve().parent / "data" / "product_reviews.csv"
    analyzer = SentimentAnalyzer(dataset)
    print(f"Model trained on {len(analyzer.pipeline.named_steps['classifier'].classes_)} sentiment classes.")
    print("Example:", analyzer.predict("The battery lasts all day and the screen looks great."))