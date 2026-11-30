# RJP-GeoBase 1.0 release gates

Scope: Portugal continental, Açores e Madeira, with coverage explicitly recorded per dataset.

- DGT: discover official collections, validate licences individually, preserve attribution and source timestamps.
- IP: validate rail/road/station geometry and reconcile station identifiers; no redistribution until authorised.
- APA: validate hydrography and basin topology.
- Terrain: verify resolution, vertical datum and coverage; never substitute missing elevation with zero.
- PK: calibrate against official anchors; expose uncertainty and discontinuities.
- Android: signed base APK, offline viewer, persistent cache and icon.
- OTA: independently version app and data; signed manifests, SHA-256, atomic activation, rollback and compatibility checks.
- Release: all tests green, real device offline and update tests, licence review, coverage report and integration tests for four consumers.

No release is labelled stable before all gates pass.
