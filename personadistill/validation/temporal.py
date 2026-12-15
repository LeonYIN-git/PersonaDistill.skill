from ..processing.temporal_filter import allowed, validate_scope


def temporal(rows: list[dict], scope: dict) -> None:
    validate_scope(scope)
    for row in rows:
        if not allowed(row["timestamp"], scope):
            raise ValueError("out of scope timestamp")
