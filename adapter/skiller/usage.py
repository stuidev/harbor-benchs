"""Map Skiller per-call token usage to Harbor; no CLI or filesystem access."""

from harbor.models.agent.context import AgentContext


TOKEN_FIELDS = {
    "n_input_tokens": "prompt_tokens",  # Already includes cached input.
    "n_cache_tokens": "cache_read_tokens",
    "n_output_tokens": "output_tokens",
}


def map_usage(response: dict, *, run_id: str, after: int, until: int | None) -> AgentContext:
    """Return this turn's totals; missing counters stay unknown, never partial."""
    if response.get("ok") is not True or response.get("status") != "OK":
        raise ValueError("Skiller usage query did not succeed")
    if response.get("run_id") != run_id:
        raise ValueError("Usage belongs to another run")
    items = response.get("usages")
    if not isinstance(items, list):
        raise ValueError("Invalid usage list")
    usages = []
    seen = set()
    for item in items:
        if not isinstance(item, dict):
            raise ValueError("Invalid usage item")
        sequence = item.get("sequence")
        if type(sequence) is not int or sequence <= after or sequence in seen or (until is not None and sequence > until):
            raise ValueError("Invalid, duplicate or out-of-range usage sequence")
        seen.add(sequence)
        usage = item.get("usage")
        if not isinstance(usage, dict):
            raise ValueError("Invalid usage counters")
        usages.append(usage)

    totals = {}
    for target, source in TOKEN_FIELDS.items():
        values = [usage.get(source) for usage in usages]
        if any(v is not None and (type(v) is not int or v < 0) for v in values):
            raise ValueError("Invalid token count")
        totals[target] = (
            sum(values) if values and all(v is not None for v in values) else None
        )
    # No cost estimate, cache-write addition or estimated-system-token addition.
    return AgentContext(**totals)
