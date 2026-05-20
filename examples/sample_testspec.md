# Test specification — Eth routing (example)

| Field | Value |
|-------|-------|
| Feature | EthRouting |
| Owner | V&V |
| Status | draft |
| SRS baseline | examples/sample_srs.rst |

## TC-ETHROUTING-001

| Field | Value |
|-------|-------|
| Title | Allowed frame forwarded VLAN 10 → 20 |
| Traces | SRS-GW-0100 |
| Type | manual |

### Preconditions

1. Gateway powered, VLAN 10 and 20 active on bench.
2. Firewall rule ``FW-12`` configured to **allow** test stream.

### Steps

1. Inject Ethernet frame with destination MAC ``AA:BB:CC:DD:EE:FF`` on VLAN 10.
2. Monitor VLAN 20 for forwarded frame.

### Expected result

Frame observed on VLAN 20 within project-defined latency `[TBD]`.

## Trace matrix

| SRS ID | Test cases | Notes |
|--------|------------|-------|
| SRS-GW-0100 | TC-ETHROUTING-001 | |
| SRS-GW-0101 | | **Gap — not covered** |
| SRS-GW-0200 | | Out of scope for this file |
