"""Synthetic specialist SLA range checks; no vendor guarantees are verified."""
import copy
import re
import unittest
from decimal import Decimal

from test_product_profile import AS_OF, EXAMPLES, FIXTURE, PROFILE, TAXONOMY, errors, validator


class SupportSlaTests(unittest.TestCase):
    def test_uptime_accepts_inclusive_bounds_precision_and_leading_zeros(self):
        for value in ("0", "000.00", "00.1", "99.999999999999999999999", "100", "0100.000"):
            with self.subTest(value=value):
                result = errors("support_sla", {**EXAMPLES["support_sla"], "uptime_sla_percent": value})
                self.assertEqual([], result)

    def test_uptime_rejects_out_of_range_and_non_decimal_values(self):
        for value in ("101", "000101", "100.000000000000000000001", "1000",
                      "-1", "+1", "1e2", "100\n", "99\r\n", " 99", "99 ",
                      "99%", "", ".5", "99.", "９９", 100, 99.9, None):
            with self.subTest(value=value):
                result = errors("support_sla", {**EXAMPLES["support_sla"], "uptime_sla_percent": value})
                self.assertEqual(1, len(result), result)
                self.assertIn("uptime_sla_percent", result[0])

    def test_uptime_range_matches_exact_decimal_comparisons(self):
        for integer in range(202):
            for fraction in ("", ".0", ".000000000000000000001", ".5", ".99999"):
                for padding in ("", "0", "000"):
                    value = f"{padding}{integer}{fraction}"
                    with self.subTest(value=value):
                        result = errors("support_sla", {**EXAMPLES["support_sla"], "uptime_sla_percent": value})
                        self.assertEqual(Decimal(value) <= 100, not result)

    def test_uptime_pattern_rejects_suffixes_with_search_semantics(self):
        schema = PROFILE["$defs"]["support_sla"]["properties"]["uptime_sla_percent"]
        while "$ref" in schema:
            schema = PROFILE["$defs"][schema["$ref"].rsplit("/", 1)[1]]
        pattern = schema["pattern"]
        for value in ("100\n", "99\r\n", "99\u2028", "99\x00", "99 percent"):
            with self.subTest(value=value):
                self.assertIsNone(re.search(pattern, value))

    def test_omitted_uptime_and_window_remain_valid(self):
        value = dict(EXAMPLES["support_sla"])
        del value["uptime_sla_percent"]
        del value["uptime_measurement_window"]
        self.assertEqual([], errors("support_sla", value))

    def test_boundary_uptime_still_requires_measurement_window(self):
        for percentage in ("0", "100"):
            with self.subTest(percentage=percentage):
                value = {**EXAMPLES["support_sla"], "uptime_sla_percent": percentage}
                del value["uptime_measurement_window"]
                result = errors("support_sla", value)
                self.assertEqual(1, len(result), result)
                self.assertIn("uptime_measurement_window", result[0])

    def test_other_decimal_units_remain_unbounded(self):
        value = {**EXAMPLES["support_sla"], "first_response_hours": "101.0001"}
        self.assertEqual([], errors("support_sla", value))

    def test_generic_application_intake_does_not_bind_specialist_range(self):
        record = copy.deepcopy(FIXTURE)
        claim = next(c for c in record["claims"] if c["field"] == "product.support.sla")
        claim["value"]["uptime_sla_percent"] = "101"
        result = validator.validate_record(record, as_of=AS_OF, taxonomy=TAXONOMY, allow_synthetic=True)
        self.assertEqual([], result)


if __name__ == "__main__":
    unittest.main()
