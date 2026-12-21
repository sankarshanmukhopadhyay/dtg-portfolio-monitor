import unittest
from dtg_monitor.findings import build_findings, validate_dispositions


class FindingsTests(unittest.TestCase):
    def test_material_release_without_cross_reference_requires_review(self):
        event = {"repository": "OpenVTC/verifiable-trust-infrastructure", "event_type": "release",
            "item_id": "420", "event_id": "release-420-first", "title": "vta-tee-v0.69.0",
            "url": "https://github.com/OpenVTC/verifiable-trust-infrastructure/releases/tag/vta-tee-v0.69.0",
            "significance": "critical", "linked_repositories": []}
        finding = build_findings([event], [], dispositions=[])[0]
        self.assertEqual("release_materiality", finding["kind"])
        self.assertEqual("unknown", finding["assurance_impact"])
        self.assertEqual("unreviewed", finding["review_status"])
        self.assertEqual([event["url"]], finding["evidence_urls"])
        # Re-publication of the same GitHub release must retain its obligation.
        event["event_id"] = "release-420-second"
        self.assertEqual(finding["fingerprint"], build_findings([event], [], dispositions=[])[0]["fingerprint"])

    def test_release_finding_does_not_duplicate_cross_reference_or_promote_editorial(self):
        base = {"repository": "example/repo", "event_type": "release", "item_id": "12",
            "event_id": "release-12", "title": "v1", "url": "https://github.com/example/repo/releases/tag/v1",
            "significance": "high", "linked_repositories": ["example/spec"]}
        findings = build_findings([base], [], dispositions=[])
        self.assertEqual(["material_cross_reference"], [f["kind"] for f in findings])
        base["linked_repositories"] = []
        base["significance"] = "low"
        self.assertEqual([], build_findings([base], [], dispositions=[]))

    def test_empty_repository_is_informational(self):
        events = [{"repository": "example/empty", "event_type": "repository_snapshot", "is_empty": True,
                   "pushed_at": None, "url": "https://github.com/example/empty"}]
        findings = build_findings(events, [], dispositions=[])
        self.assertEqual("empty_repository", findings[0]["kind"])
        self.assertEqual("informational", findings[0]["severity"])
        self.assertEqual("informational", findings[0]["urgency"])
        self.assertEqual("open", findings[0]["state"])
        self.assertTrue(findings[0]["fingerprint"])

    def test_collection_warning_becomes_action_required_finding(self):
        warnings = [{"repository": "example/repo", "stream": "issues", "message": "API unavailable",
                     "url": "https://github.com/example/repo"}]
        finding = build_findings([], warnings, dispositions=[])[0]
        self.assertEqual("collection_warning", finding["kind"])
        self.assertEqual("urgent", finding["urgency"])
        self.assertEqual("unknown", finding["assurance_impact"])
        self.assertEqual("action-required", finding["review_status"])

    def test_consolidated_change_produces_one_finding_with_all_evidence(self):
        events = [{"repository": "example/repo", "event_type": "pull_request", "event_id": "pr-7",
            "change_unit_key": "unit-1", "title": "feat!: change authority contract",
            "body": "Breaking authority permission change", "url": "https://github.com/example/repo/pull/7",
            "significance": "critical", "significance_reasons": ["authority-semantics", "normative-language"],
            "linked_repositories": ["example/spec"], "correlated_events": [{"event_type": "commit",
                "item_id": "abc", "url": "https://github.com/example/repo/commit/abc"}]}]
        finding = build_findings(events, [], dispositions=[])[0]
        self.assertEqual("material_cross_reference", finding["kind"])
        self.assertEqual("high", finding["materiality"])
        self.assertEqual("elevated", finding["urgency"])
        self.assertEqual("potentially-breaking", finding["assurance_impact"])
        self.assertEqual(2, len(finding["evidence_urls"]))

    def test_governed_disposition_overlays_matching_fingerprint(self):
        events = [{"repository": "example/empty", "event_type": "repository_snapshot", "is_empty": True,
                   "pushed_at": None, "url": "https://github.com/example/empty"}]
        generated = build_findings(events, [], dispositions=[])[0]
        dispositions = [{
            "fingerprint": generated["fingerprint"], "state": "not-applicable",
            "authority": {"actor": "maintainer", "basis": "repository governance"},
            "disposition": {"reason": "Intentionally empty lifecycle placeholder", "recorded_at": "2026-08-25T03:30:00Z",
                            "evidence": ["https://github.com/example/empty"]},
        }]
        finding = build_findings(events, [], dispositions=dispositions)[0]
        self.assertEqual("not-applicable", finding["state"])
        self.assertEqual("maintainer", finding["authority"]["actor"])
        self.assertEqual("no-action", finding["review_status"])

    def test_disposition_requires_authority(self):
        with self.assertRaises(ValueError):
            validate_dispositions([{"fingerprint": "a" * 24, "state": "resolved",
                                    "disposition": {"reason": "done", "recorded_at": "2026-08-25T00:00:00Z"}}])


if __name__ == "__main__":
    unittest.main()
