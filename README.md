# Service Ticket Reopen Report

Find support cases that reopened after closure. This local command ranks tickets for quality review and reports closure counts and the latest observed status. A repeated snapshot of the same state does not count as a transition.

## Run the example

Download the repository, enter its directory and use Python 3.10+ with SQLite 3.25+.

    python report.py examples/history.csv
    python -m unittest discover -s tests -v

The sample contains interleaved and out-of-order events. P-12 closes twice and reopens once. P-13 closes once and stays closed.

## Data contract

Provide UTF-8 CSV with the header ticket,seq,status. Ticket identifiers are case-sensitive after trimming outer whitespace. Each ticket needs a unique nonnegative integer sequence per event, up to the signed 64-bit maximum. Gaps are allowed. Status is exactly open or closed. Duplicate sequence numbers abort the report. Use synthetic identifiers when sharing output.

## Query and interpretation

report.py validates the file and loads it into a fresh in-memory SQLite database. report.sql uses LAG within each ticket to compare adjacent statuses and ROW_NUMBER to select the latest. The first observed closed state counts as a closure. A reopen requires a preceding closed observation. A truncated history can therefore undercount earlier cycles. JSON rows sort by reopen count descending and then ticket ID. An empty history with headers yields an empty array.

examples/ contains demo data and tests/ covers boundary cases. Available RAM limits export size. This release supports two states and a single export. A future extension could map vendor-specific states. See faq.md for interpretation, CONTRIBUTING.md for changes and LICENSE for terms.
