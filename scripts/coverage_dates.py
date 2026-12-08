"""Coverage date consistency only; not source truth, freshness or acceptance."""
from __future__ import annotations

import datetime as dt


def resolve_as_of(value):
    """Select one UTC date, rejecting non-date explicit values."""
    if value is None:
        return dt.datetime.now(dt.timezone.utc).date()
    if type(value) is not dt.date:
        raise ValueError("coverage as_of must be a datetime.date, not a datetime")
    return value


def _date(value, label, as_of):
    try:
        if not isinstance(value, str):
            raise ValueError()
        parsed = dt.date.fromisoformat(value)
        if parsed.isoformat() != value or parsed > as_of:
            raise ValueError()
    except (TypeError, ValueError):
        raise ValueError(
            f"{label} requires a real, nonfuture canonical ISO date"
        ) from None
    return parsed


def validate_coverage_dates(ledger, *, as_of=None):
    """Return the snapshot and per-category cutoffs as ``datetime.date`` values.

    Historical snapshots are valid. A cutoff bounds recorded observations; it
    does not establish market completeness, source freshness or acceptance.
    Rows with no sightings may omit their cutoff or explicitly use null.
    """
    as_of = resolve_as_of(as_of)
    if not isinstance(ledger, dict):
        raise ValueError("coverage ledger must be an object")
    snapshot = _date(ledger.get("snapshot_date"), "coverage snapshot", as_of)
    rows = ledger.get("rows")
    if not isinstance(rows, list):
        raise ValueError("coverage rows must be a list")
    cutoffs = {}
    for row in rows:
        if not isinstance(row, dict):
            raise ValueError("coverage row must be an object")
        cid = row.get("category_id")
        if not isinstance(cid, str) or not cid.strip():
            raise ValueError("coverage row requires a nonempty category ID")
        if cid in cutoffs:
            raise ValueError("duplicate coverage category")
        count = row.get("candidate_sightings_count")
        if type(count) is not int or count < 0:
            raise ValueError("coverage counts must be nonnegative integers")
        scope = row.get("survey_scope")
        if not isinstance(scope, dict):
            raise ValueError(f"{cid}: coverage survey scope must be an object")
        raw_cutoff = scope.get("cutoff_date")
        if raw_cutoff is None:
            if count:
                raise ValueError(f"{cid}: coverage sightings require a survey cutoff date")
            cutoffs[cid] = None
            continue
        cutoff = _date(raw_cutoff, f"{cid}: coverage survey cutoff", as_of)
        if cutoff > snapshot:
            raise ValueError(f"{cid}: coverage survey cutoff exceeds snapshot date")
        cutoffs[cid] = cutoff
    return snapshot, cutoffs


def validate_sighting_date(accessed_on, *, cutoff, as_of=None):
    """Require an actual sighting date within its category's declared cutoff.

    Call with the cutoff returned by ``validate_coverage_dates``. This also
    rejects actual sightings under a null cutoff even if a ledger count is zero.
    """
    as_of = resolve_as_of(as_of)
    if cutoff is None:
        raise ValueError("coverage sightings require a survey cutoff date")
    if type(cutoff) is not dt.date or cutoff > as_of:
        raise ValueError("coverage sighting cutoff must be a nonfuture datetime.date")
    accessed = _date(accessed_on, "coverage candidate access", as_of)
    if accessed > cutoff:
        raise ValueError("coverage candidate access exceeds survey cutoff date")
    return accessed
