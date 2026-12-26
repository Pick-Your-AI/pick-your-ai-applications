import pathlib
import unittest


ROOT = pathlib.Path(__file__).resolve().parents[1]


class ReviewPolicyDocumentationTests(unittest.TestCase):
    def test_merge_threshold_and_role_requirements_are_explained(self):
        guide = (ROOT / "CONTRIBUTING.md").read_text()
        policy = (ROOT / "docs/REVIEW_POLICY.md").read_text()
        self.assertIn("two distinct non-author approvals", policy)
        for text in (guide, policy):
            self.assertIn("role requirements may be satisfied by the same reviewers", text)
            self.assertIn("additional approvals may be needed", text)
        self.assertIn("application research reviewer", guide)
        self.assertIn("each affected receiving owner", guide)
        self.assertIn("one non-author maintainer", policy.lower())
        self.assertIn("research #40", policy)

    def test_historical_ruleset_readback_is_identified_as_historical(self):
        policy = (ROOT / "docs/REVIEW_POLICY.md").read_text()
        self.assertIn("historical snapshot", policy)
        self.assertIn("One approving review", policy)


if __name__ == "__main__":
    unittest.main()
