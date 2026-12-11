import unittest
from unittest.mock import patch

from app import app


class MaximumScoreTest(unittest.TestCase):
    def test_analyze_returns_100_when_all_categories_receive_full_credit(self):
        transcript = (
            "Feeling great! My name is Ada, sixteen years old. School excites me. "
            "Our family celebrates music. Hobbies include swimming. Born in Canada, "
            "I dream big. Fun fact: parrots fascinate everyone. Painting showcases "
            "my strengths. Winning gold felt wonderful. Last year, we earned a medal! Thank you."
        )
        duration = len(transcript.split()) / 2

        with patch("logic.tool") as grammar_tool, app.test_client() as client:
            grammar_tool.check.return_value = []
            response = client.post(
                "/analyze", json={"transcript": transcript, "duration": duration}
            )

        self.assertEqual(response.status_code, 200)
        scores = response.get_json()
        self.assertEqual(scores.pop("total_score"), 100)
        self.assertEqual(scores["Keyword_Score"], 30)
        self.assertEqual(sum(scores.values()), 100)


if __name__ == "__main__":
    unittest.main()
