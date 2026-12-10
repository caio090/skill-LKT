import importlib.util
import pathlib
import unittest

spec = importlib.util.spec_from_file_location("costs", pathlib.Path(__file__).with_name("calcular-custos.py"))
costs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(costs)


class CostsTest(unittest.TestCase):
    def config(self):
        return {"currency": "BRL", "tariff_source": "fixture", "tariff_checked_at": "2026-12-10",
                "periods": [{"name": "A", "country": "BR", "category": "UTILITY", "contacts": 100,
                             "attempts": 3, "unit_price": "0.035"}]}

    def test_attempts_are_total_not_additional(self):
        result = costs.calculate(self.config())
        self.assertEqual(result["first"]["messages"], 100)
        self.assertEqual(result["maximum"]["messages"], 300)
        self.assertEqual(result["maximum"]["total_estimate"], "10.50")

    def test_deduplicate_only_inside_each_period(self):
        config = self.config()
        config["periods"][0]["contacts"] = ["+5589999999999", "55 89 99999-9999"]
        config["periods"].append(dict(config["periods"][0]))
        self.assertEqual(costs.calculate(config)["first"]["messages"], 2)

    def test_marketing_requires_explicit_approval(self):
        config = self.config()
        config["periods"][0]["category"] = "MARKETING"
        with self.assertRaises(ValueError):
            costs.calculate(config)
        config["allow_marketing"] = True
        with self.assertRaises(ValueError):
            costs.calculate(config)
        config["marketing_authorization"] = "fixture approval"
        self.assertEqual(costs.calculate(config)["first"]["messages"], 100)

    def test_taxes_and_provider_are_separate(self):
        config = self.config()
        config.update(tax_rate="0.1", provider_per_message="0.01", provider_monthly="5")
        result = costs.calculate(config)["first"]
        self.assertEqual(result["meta"], "3.50")
        self.assertEqual(result["provider_variable"], "1.00")
        self.assertEqual(result["tax_estimate"], "0.45")
        self.assertEqual(result["total_estimate"], "9.95")

    def test_invalid_inputs_are_rejected(self):
        for field, value in [("contacts", -1), ("attempts", 0), ("unit_price", "NaN"),
                             ("contacts", ["not-a-phone"]), ("category", "UNKNOWN")]:
            config = self.config()
            config["periods"][0][field] = value
            with self.assertRaises(ValueError):
                costs.calculate(config)

    def test_unknown_costs_are_not_hidden(self):
        result = costs.calculate(self.config())
        self.assertIn("operation_monthly", result["excluded_components"])

    def test_all_monthly_occurrences_are_counted(self):
        config = self.config()
        config["periods"][0]["events_per_month"] = 2
        self.assertEqual(costs.calculate(config)["maximum"]["messages"], 600)


if __name__ == "__main__":
    unittest.main()
