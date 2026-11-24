"""Minimal, auditable information-governance rules."""
from __future__ import annotations
from dataclasses import dataclass, field
from enum import Enum
from typing import Optional, Tuple

class AccessClass(str, Enum):
    PUBLIC = "public"
    INTERNAL = "internal"
    CONFIDENTIAL = "confidential"
    RESTRICTED = "restricted"

@dataclass(frozen=True)
class Uncertainty:
    """Preserve ambiguity and uncertainty instead of silently resolving it."""
    status: str = "unspecified"
    alternatives: Tuple[str, ...] = ()
    confidence: Optional[float] = None
    unresolved_questions: Tuple[str, ...] = ()

    def __post_init__(self) -> None:
        if self.confidence is not None and not 0.0 <= self.confidence <= 1.0:
            raise ValueError("confidence must lie between 0 and 1")

@dataclass(frozen=True)
class InformationRecord:
    """Information plus relevance, provenance, and access metadata."""
    record_id: str
    content: str
    access_class: AccessClass
    functionally_relevant: bool
    relevance_rationale: str = ""
    authorised_recipients: Tuple[str, ...] = ()
    source: str = ""
    collected_at: str = ""
    uncertainty: Uncertainty = field(default_factory=Uncertainty)

    def __post_init__(self) -> None:
        if not self.record_id.strip():
            raise ValueError("record_id must not be empty")
        if self.functionally_relevant and not self.relevance_rationale.strip():
            raise ValueError("relevant records require a relevance_rationale")
        if self.access_class is AccessClass.PUBLIC and self.authorised_recipients:
            raise ValueError("public records do not need recipient allow-lists")

@dataclass(frozen=True)
class DisclosureDecision:
    allowed: bool
    reason: str
    content: Optional[str] = None
    record_id: str = ""
    recipient: str = ""

def assess_disclosure(record: InformationRecord, recipient: str) -> DisclosureDecision:
    """Fail closed; denied decisions never return the protected content."""
    if not record.functionally_relevant:
        return DisclosureDecision(False, "not_functionally_relevant", None, record.record_id, recipient)
    if record.access_class is not AccessClass.PUBLIC and recipient not in record.authorised_recipients:
        return DisclosureDecision(False, "recipient_not_authorised", None, record.record_id, recipient)
    return DisclosureDecision(True, "relevant_and_authorised", record.content, record.record_id, recipient)
