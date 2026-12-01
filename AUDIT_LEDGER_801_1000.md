<!-- 200-ID audit window 0801–1000; current Exceptional 100-file grant authorizes 0801–0900 only. IDs 0901–1000 require a separate explicit grant. -->

# RustChunk — Starling Source Audit Ledger (0801–1000)

Source repository/ref: `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`  
Pinned recursive tree: `6acb102d50d80693b093ea955441659e2e438a09`  
RustChunk repository/branch: `rustchunkedition-blip/RustChunk` / `audit/initial-review`

This is the single cumulative Ledger for the full 200-ID window 0801–1000. The current user authorization covers only IDs 0801–0900 (the first 100-ID half). IDs 0901–1000 are not authorized and must not be fetched or inspected until a separate explicit grant is issued.

At the initial freeze, IDs 0801–0900 are selected in the Master Register as `UNREVIEWED`. No source contents have yet been reviewed for this window. Add exactly one fully populated 15-field record per authorized source, in ID order, only after fetching the pinned blob, validating its exact SHA and byte size, and reading through EOF (or using the approved evidence method for a non-text file). The four current checkpoints are 0801–0825, 0826–0850, 0851–0875 and 0876–0900. Each checkpoint must be committed, read back and independently QA-verified before continuing.

The filename identifies the complete 200-ID window, not the current number of records. Maximum capacity: 200 records.

