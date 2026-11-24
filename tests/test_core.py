import unittest
from aie_governance import AccessClass, InformationRecord, Uncertainty, assess_disclosure

class DisclosureTests(unittest.TestCase):
    def test_irrelevant_information_is_not_propagated(self):
        item = InformationRecord("r1", "background", AccessClass.PUBLIC, False)
        result = assess_disclosure(item, "analyst")
        self.assertFalse(result.allowed)
        self.assertIsNone(result.content)
        self.assertEqual(result.reason, "not_functionally_relevant")

    def test_confidential_information_is_denied_by_default(self):
        item = InformationRecord("r2", "secret", AccessClass.CONFIDENTIAL, True,
                                  "Changes the decision.")
        result = assess_disclosure(item, "unauthorised")
        self.assertFalse(result.allowed)
        self.assertIsNone(result.content)
        self.assertEqual(result.reason, "recipient_not_authorised")

    def test_authorised_recipient_receives_relevant_confidential_information(self):
        item = InformationRecord("r3", "team detail", AccessClass.CONFIDENTIAL, True,
                                  "Changes the workstream decision.", ("team-a",))
        result = assess_disclosure(item, "team-a")
        self.assertTrue(result.allowed)
        self.assertEqual(result.content, "team detail")

    def test_uncertainty_is_preserved(self):
        uncertainty = Uncertainty("contested", ("hypothesis-a", "hypothesis-b"), 0.6,
                                  ("Which mechanism dominates?",))
        item = InformationRecord("r4", "estimate", AccessClass.PUBLIC, True,
                                 "Needed for scenario comparison.", uncertainty=uncertainty)
        self.assertEqual(item.uncertainty.alternatives, ("hypothesis-a", "hypothesis-b"))
        self.assertEqual(item.uncertainty.status, "contested")

    def test_invalid_confidence_is_rejected(self):
        with self.assertRaises(ValueError):
            Uncertainty(confidence=1.2)

    def test_relevant_record_requires_a_rationale(self):
        with self.assertRaises(ValueError):
            InformationRecord("r5", "x", AccessClass.PUBLIC, True)

if __name__ == "__main__":
    unittest.main()
