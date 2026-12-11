# FAQ

## 1. What is the report?

A local command that ranks service tickets by observed reopenings.

## 2. Which reporting problem does it solve?

Repeated status snapshots inflate naïve counts. The query counts changes within each ticket.

## 3. Who can use it?

A support analyst can shortlist cases for closure-quality review.

## 4. Which figures are included?

Each row contains the ticket ID, closure count, reopen count and latest status.

## 5. Which language implements the tool?

Python validates input and SQL calculates transitions.

## 6. Which database technology is used?

An in-memory SQLite database uses window functions over each ticket history.

## 7. What are the requirements?

Use Python 3.10 or later with SQLite 3.25 or later and enough RAM for the export.

## 8. How do I install it?

Download the repository and keep report.sql beside report.py. No external Python package is needed.

## 9. How do I configure my export?

Rename and order the columns as ticket,seq,status and map source states to open or closed.

## 10. How do I try the example?

Run python report.py examples/history.csv in the checkout.

## 11. Where is the reporting logic?

report.sql contains the window query. report.py loads the data and serializes the result.

## 12. How does it recognize a reopen?

An open row counts when the previous row by sequence for the same ticket was closed.

## 13. Which sequence values work?

Use nonnegative decimal integers within signed 64-bit range. Sequence gaps are acceptable.

## 14. How is output ordered?

Tickets with more reopenings appear first. Ties use ascending ticket identifiers.

## 15. How can I customize ranking?

Edit the final ORDER BY clause in a local copy of report.sql and update its tests.

## 16. What happens with invalid input?

The CLI reports an error to standard error and exits with status 2.

## 17. Why is my first closed row counted?

It marks the beginning of the first observed closed period even if the export starts mid-case.

## 18. How do I investigate duplicate sequences?

Look for repeated numeric sequence values within a ticket, including variants such as 1 and 01.

## 19. How do I test it?

Run python -m unittest discover -s tests -v from the repository root.

## 20. How can I contribute a reporting rule?

Include a small export and hand-calculated expected results with your query change.

## 21. What are the limitations?

Only binary status histories are supported. The report cannot infer changes between recorded observations.

## 22. Can I run it on a live service database?

Export a consistent CSV snapshot first. The command creates its own temporary database.

## 23. What enhancement could be added?

A configurable mapping could normalize resolved and pending states from different help desks.

## 24. How do I protect customer information?

Use opaque ticket identifiers and omit messages and customer details. Reports reproduce the supplied IDs.

## 25. Where is a worked example?

The README interprets both tickets in examples/history.csv.
