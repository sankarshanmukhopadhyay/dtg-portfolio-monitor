from __future__ import annotations

from datetime import datetime, timezone
from typing import Any
import hashlib

from .config import finding_dispositions

LIFECYCLE_STATES = {"open", "resolved", "superseded", "duplicate", "accepted-risk", "not-applicable"}
DISPOSITION_STATES = LIFECYCLE_STATES - {"open"}
REVIEW_STATES = {"unreviewed", "triaged", "action-required", "no-action", "observed"}
URGENCY_ORDER = {"urgent": 0, "elevated": 1, "routine": 2, "informational": 3}


def _fingerprint(kind: str, repository: str, subject: str) -> str:
    return hashlib.sha256(f"{kind}|{repository}|{subject}".encode()).hexdigest()[:24]


def _finding(*, kind: str, repository: str, subject: str, title: str, summary: str,
             evidence_urls: list[str], related_repositories: list[str], materiality: str,
             urgency: str, assurance_impact: str = "none", review_status: str = "unreviewed") -> dict[str, Any]:
    fingerprint = _fingerprint(kind, repository, subject)
    return {
        "finding_id": fingerprint[:20], "fingerprint": fingerprint, "kind": kind,
        "severity": materiality, "materiality": materiality, "urgency": urgency,
        "assurance_impact": assurance_impact, "repository": repository, "title": title,
        "summary": summary, "evidence_urls": list(dict.fromkeys(url for url in evidence_urls if url)),
        "related_repositories": sorted(set(related_repositories)), "state": "open",
        "review_status": review_status, "authority": None, "disposition": None,
        "related_findings": [], "successor_finding": None,
    }


def validate_dispositions(dispositions: list[dict[str, Any]]) -> None:
    seen: set[str] = set()
    for index, item in enumerate(dispositions):
        prefix = f"dispositions[{index}]"
        fingerprint = item.get("fingerprint")
        if not isinstance(fingerprint, str) or len(fingerprint) != 24:
            raise ValueError(f"{prefix}.fingerprint must be a 24-character finding fingerprint")
        if fingerprint in seen:
            raise ValueError(f"duplicate finding disposition for {fingerprint}")
        seen.add(fingerprint)
        if item.get("state") not in DISPOSITION_STATES:
            raise ValueError(f"{prefix}.state must be one of {sorted(DISPOSITION_STATES)}")
        authority = item.get("authority")
        if not isinstance(authority, dict) or not authority.get("actor") or not authority.get("basis"):
            raise ValueError(f"{prefix}.authority requires actor and basis")
        disposition = item.get("disposition")
        if not isinstance(disposition, dict) or not disposition.get("reason") or not disposition.get("recorded_at"):
            raise ValueError(f"{prefix}.disposition requires reason and recorded_at")
        try:
            datetime.fromisoformat(str(disposition["recorded_at"]).replace("Z", "+00:00"))
        except ValueError as exc:
            raise ValueError(f"{prefix}.disposition.recorded_at must be RFC3339-compatible") from exc
        if not isinstance(disposition.get("evidence", []), list):
            raise ValueError(f"{prefix}.disposition.evidence must be a list")


def apply_dispositions(findings: list[dict[str, Any]], dispositions: list[dict[str, Any]]) -> list[dict[str, Any]]:
    validate_dispositions(dispositions)
    by_fingerprint = {item["fingerprint"]: item for item in dispositions}
    result: list[dict[str, Any]] = []
    for finding in findings:
        updated = dict(finding)
        decision = by_fingerprint.get(finding["fingerprint"])
        if decision:
            updated["state"] = decision["state"]
            updated["review_status"] = decision.get("review_status", "no-action")
            updated["authority"] = decision["authority"]
            updated["disposition"] = decision["disposition"]
            updated["related_findings"] = decision.get("related_findings", [])
            updated["successor_finding"] = decision.get("successor_finding")
        result.append(updated)
    return result


def _event_evidence(event: dict[str, Any]) -> list[str]:
    urls = [event.get("url")]
    urls.extend(item.get("url") for item in event.get("correlated_events", []))
    return [url for url in urls if url]


def _assurance_impact(event: dict[str, Any]) -> str:
    reasons = set(event.get("significance_reasons", []))
    text = f"{event.get('title', '')} {event.get('body', '')}".lower()
    if any(token in text for token in ("breaking", "must not", "shall not", "revocation", "permission", "authority")):
        return "potentially-breaking"
    if reasons & {"security-privacy", "normative-language", "authority-semantics", "interoperability"}:
        return "unknown"
    return "none"


def build_findings(events: list[dict[str, Any]], collection_warnings: list[dict[str, Any]],
                   stale_after_days: int = 90, dispositions: list[dict[str, Any]] | None = None) -> list[dict[str, Any]]:
    """Build findings from consolidated units and overlay governed dispositions."""
    now = datetime.now(timezone.utc)
    findings: list[dict[str, Any]] = []
    snapshots = {e["repository"]: e for e in events if e["event_type"] == "repository_snapshot"}
    activity = [e for e in events if e["event_type"] != "repository_snapshot"]

    for repository, snapshot in snapshots.items():
        if snapshot.get("is_empty"):
            findings.append(_finding(kind="empty_repository", repository=repository, subject="repository",
                title="Repository has no commits",
                summary="GitHub reports that the repository is empty. This is a valid lifecycle condition, not a collection failure.",
                evidence_urls=[snapshot["url"]], related_repositories=[], materiality="informational",
                urgency="informational", review_status="observed"))
        pushed_at = snapshot.get("pushed_at")
        if pushed_at:
            pushed = datetime.fromisoformat(pushed_at.replace("Z", "+00:00"))
            age = (now - pushed).days
            if age >= stale_after_days:
                findings.append(_finding(kind="stale_repository", repository=repository, subject=pushed_at,
                    title=f"No repository push for {age} days",
                    summary=f"The latest recorded push is {age} days old. Review whether the repository is dormant, transitional, or intentionally stable.",
                    evidence_urls=[snapshot["url"]], related_repositories=[], materiality="low", urgency="routine"))

    for event in activity:
        # A material release without an explicit cross-repository reference is
        # still a review obligation. Its tag URL is not an immutable source pin,
        # and significance alone cannot establish assurance impact.
        if (event.get("event_type") == "release"
                and event.get("significance") in {"high", "critical"}
                and not event.get("linked_repositories")):
            findings.append(_finding(kind="release_materiality", repository=event["repository"],
                subject=str(event.get("item_id") or event.get("event_id")),
                title=event.get("title", ""),
                summary="A high-significance release needs a source-pinned changeset and assurance-impact review; release metadata alone does not establish reassessment or PASS.",
                evidence_urls=_event_evidence(event), related_repositories=[],
                materiality=event["significance"], urgency="elevated",
                assurance_impact="unknown"))
        if event.get("linked_repositories") and event.get("significance") in {"critical", "high"}:
            impact = _assurance_impact(event)
            findings.append(_finding(kind="material_cross_reference", repository=event["repository"],
                subject=f"{event.get('repository')}|{event.get('change_unit_key', event.get('event_id'))}",
                title=event["title"], summary="A material consolidated change unit explicitly references another monitored repository and may require cross-workstream examination.",
                evidence_urls=_event_evidence(event), related_repositories=event["linked_repositories"],
                materiality="high" if event.get("significance") == "critical" else event.get("significance", "medium"),
                urgency="elevated" if impact in {"unknown", "potentially-breaking"} else "routine", assurance_impact=impact))

    for warning in collection_warnings:
        findings.append(_finding(kind="collection_warning", repository=warning["repository"], subject=warning["stream"],
            title=f"Collection gap in {warning['stream']}", summary=warning["message"],
            evidence_urls=[warning.get("url")] if warning.get("url") else [], related_repositories=[],
            materiality="medium", urgency="urgent", assurance_impact="unknown", review_status="action-required"))

    findings = apply_dispositions(findings, finding_dispositions() if dispositions is None else dispositions)
    return sorted(findings, key=lambda f: (1 if f["state"] != "open" else 0,
        URGENCY_ORDER.get(f["urgency"], 9), f["repository"], f["kind"], f["fingerprint"]))
