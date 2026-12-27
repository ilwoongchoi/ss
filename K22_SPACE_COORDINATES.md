# (pointer) K22 space coordinates: the canonical copy has moved to k22/

This root copy is a deprecated earlier version and is discarded. Canonical: k22/K22_SPACE_COORDINATES.md.

The core statement of this copy is wrong:

- Root copy: g is a depth band, a geological (bedrock) interval, not latitude.
- Actual: g is a latitude band, 128 of 128 match. Band edges 37, 39, 41, 51.75, 53.2, 54.4, 55.9, with g0 open at the lower end so the southern hemisphere is included. 123 country centroids plus 5 boundary rows (Greece, Portugal, Korea, Denmark, Russia) recomputed from capital coordinates give 128 of 128.
- Recalculation: k22/k22_audit_claims.py counts the g-match column of k22/K22_XYZ_128.csv and confirms 128 of 128.

The 3D coordinates (geocentric XYZ, 128 of 128 unique points) exist only in k22/K22_XYZ_128.csv and in the k22/ canonical documents.

English only from 2026-12-27. See REPO_LANGUAGE.md.
