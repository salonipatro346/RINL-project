import unittest


class ServerTests(unittest.TestCase):
    def test_predict_route_exists(self):
        try:
            from backend.server import app
        except ModuleNotFoundError as exc:
            self.fail(f"Server module not found: {exc}")

        client = app.test_client()
        response = client.post(
            "/predict",
            json={
                "aggregated_power": 100,
                "voltage": 230,
                "current": 0.5,
                "power": 110,
            },
        )

        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertIn("appliance", data)
        self.assertIn("confidence", data)
        self.assertGreaterEqual(float(data["confidence"]), 0)


if __name__ == "__main__":
    unittest.main()
