import unittest

from app import app


class SentimentAppTests(unittest.TestCase):
    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()
        self.login()

    def login(self, username="demo", password="review123"):
        return self.client.post(
            "/login", data={"username": username, "password": password}
        )

    def test_analyzer_requires_login(self):
        anonymous_client = app.test_client()
        response = anonymous_client.get("/")
        self.assertEqual(response.status_code, 302)
        self.assertIn("/login", response.location)

    def test_login_rejects_incorrect_password(self):
        anonymous_client = app.test_client()
        response = anonymous_client.post(
            "/login", data={"username": "demo", "password": "wrong"}
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"incorrect", response.data)

    def test_logout_ends_session(self):
        response = self.client.post("/logout")
        self.assertEqual(response.status_code, 302)
        self.assertEqual(self.client.get("/").status_code, 302)

    def test_homepage_loads(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Review sentiment", response.data)

    def test_json_review_returns_sentiment_and_confidence(self):
        response = self.client.post(
            "/analyze",
            json={"review": "Excellent quality and fast delivery, I love this purchase."},
        )
        self.assertEqual(response.status_code, 200)
        result = response.get_json()
        self.assertEqual(result["sentiment"], "positive")
        self.assertGreaterEqual(result["confidence"], 0)
        self.assertLessEqual(result["confidence"], 100)

    def test_model_recognizes_each_sentiment_class(self):
        examples = {
            "negative": "Poor quality, broken after one day, and terrible support.",
            "neutral": "The package included a device and a charging cable.",
        }
        for expected, review in examples.items():
            with self.subTest(sentiment=expected):
                response = self.client.post("/analyze", json={"review": review})
                self.assertEqual(response.get_json()["sentiment"], expected)

    def test_empty_review_is_rejected(self):
        response = self.client.post("/analyze", json={"review": "  "})
        self.assertEqual(response.status_code, 400)
        self.assertIn("error", response.get_json())

    def test_oversized_review_is_rejected(self):
        response = self.client.post("/analyze", json={"review": "x" * 2001})
        self.assertEqual(response.status_code, 400)


if __name__ == "__main__":
    unittest.main()