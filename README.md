# AIE Information Governance

A small, fail-closed Python foundation for this principle:

> Reduce functionally relevant information asymmetries; preserve legitimate ambiguity; protect legitimate secrets.

## Initial scope

- Functional relevance: propagate an item only when its inclusion can affect the programme's investigation or an enabled decision.
- Confidentiality: disclose non-public information only to explicitly authorised recipients. Denied decisions return no content.
- Ambiguity: preserve alternatives, confidence, status, and unresolved questions as explicit metadata.
- Provenance: records can carry source and collection-time metadata.

This is an initial policy primitive, not a complete identity-management, cryptographic, legal-compliance, or multi-agent authorisation system. The calling application remains responsible for authenticating recipients and maintaining trustworthy authorisation lists.

## Run tests

    python -m unittest discover -s tests -v

## Minimal example

    from aie_governance import AccessClass, InformationRecord, assess_disclosure

    item = InformationRecord(
        record_id="dataset-001",
        content="A decision-relevant observation",
        access_class=AccessClass.CONFIDENTIAL,
        functionally_relevant=True,
        relevance_rationale="Changes the comparison of two policy options.",
        authorised_recipients=("research-team",),
        source="documented-source",
    )
    result = assess_disclosure(item, "research-team")
    if result.allowed:
        consume(result.content)

Do not place credentials, secrets, or sensitive raw material in logs. Log decision metadata and identifiers instead.
