"""Deterministic grounded-answer scoring and PII redaction."""
from dataclasses import dataclass
import re

EMAIL = re.compile(r"(?i)\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b")
PHONE = re.compile(r"(?<!\d)\+?\d[\d() .-]{7,}\d(?!\d)")

@dataclass(frozen=True)
class Evaluation:
    covered_claims: int
    total_claims: int
    groundedness: float

def redact(text: str) -> str:
    return PHONE.sub("[REDACTED_PHONE]", EMAIL.sub("[REDACTED_EMAIL]", text))

def evaluate(claim_sources: dict[str, tuple[str, ...]]) -> Evaluation:
    if not claim_sources:
        raise ValueError("No claims to evaluate")
    if any(not claim.strip() for claim in claim_sources):
        raise ValueError("Empty claim")
    covered = sum(bool(tuple(s for s in sources if s.strip())) for sources in claim_sources.values())
    total = len(claim_sources)
    return Evaluation(covered, total, covered / total)
