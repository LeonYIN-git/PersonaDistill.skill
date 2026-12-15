def consent(cfg: dict, sources: list) -> dict:
    if cfg["authorized"] is not True:
        raise ValueError("explicit authorization required")
    return dict(
        authorized=True,
        use="local-simulation",
        sources=sorted(sources),
        retention_days=cfg["retention_days"],
        contact_masking=True,
        anonymized=cfg["anonymize"],
    )
