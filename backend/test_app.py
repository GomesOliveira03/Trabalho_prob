import unittest

import pandas as pd

from backend.app import FIELDS, app, class_indices, feature_order, model, threshold


class PredictionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.client = app.test_client()

    def setUp(self):
        self.profile = {
            "physicalActivity": 1, "highChol": 0, "difficultyWalking": 0,
            "heartDisease": 0, "highBP": 0, "sex": 0, "ageGroup": 1,
            "generalHealth": 1, "bmi": 22.5,
        }

    def test_returns_both_classes_from_the_saved_model(self):
        positive = dict.fromkeys(self.profile, 1)
        positive.update(physicalActivity=0, ageGroup=13, generalHealth=5, bmi=39.5)
        labels = ("Sem indicativo de diabetes", "Indicativo de pré-diabetes ou diabetes")
        for expected, profile in enumerate((self.profile, positive)):
            with self.subTest(expected=expected):
                response = self.client.post("/predict", json=profile)
                self.assertEqual(response.status_code, 200)
                self.assertEqual(response.json["prediction"], expected)
                self.assertEqual(response.json["label"], labels[expected])
                values = {
                    column: profile[field]
                    for field, (column, _, _) in FIELDS.items()
                }
                features = pd.DataFrame([values], columns=feature_order)
                probabilities = model.predict_proba(features)[0]
                predicted_class = int(probabilities[class_indices[1]] >= threshold)
                self.assertEqual(predicted_class, expected)
                self.assertAlmostEqual(
                    response.json["probability"],
                    float(probabilities[class_indices[predicted_class]]),
                )
                self.assertLessEqual(response.json["probability"], 1.0)

    def test_rejects_invalid_inputs(self):
        missing = self.profile.copy()
        del missing["sex"]
        cases = [
            missing, [], dict(self.profile, ageGroup=24),
            dict(self.profile, generalHealth=0), dict(self.profile, highBP=True),
            dict(self.profile, bmi=11.9), dict(self.profile, bmi=98.1), dict(self.profile, bmi=float("inf")),
        ]
        for profile in cases:
            with self.subTest(profile=profile):
                response = self.client.post("/predict", json=profile)
                self.assertEqual(response.status_code, 400)
                self.assertTrue(response.json["error"])

    def test_rejects_malformed_json(self):
        response = self.client.post("/predict", data="{", content_type="application/json")
        self.assertEqual(response.status_code, 400)
        self.assertTrue(response.json["error"])

    def test_serves_the_form_and_its_assets(self):
        for route in ("/", "/style.css", "/script.js"):
            with self.subTest(route=route), self.client.get(route) as response:
                self.assertEqual(response.status_code, 200)


if __name__ == "__main__":
    unittest.main()
