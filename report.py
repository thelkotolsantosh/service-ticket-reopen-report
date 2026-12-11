"""Rank service tickets by observed reopenings in a CSV history."""
import argparse
import csv
import json
import sqlite3
from contextlib import closing
from pathlib import Path


def report(stream):
    reader = csv.DictReader(stream, strict=True)
    if reader.fieldnames != ["ticket", "seq", "status"]:
        raise ValueError("expected header ticket,seq,status")
    with closing(sqlite3.connect(":memory:")) as db:
        db.row_factory = sqlite3.Row
        db.execute("CREATE TABLE events(ticket TEXT, seq INTEGER, status TEXT, PRIMARY KEY(ticket,seq))")
        for row in reader:
            ticket = (row["ticket"] or "").strip()
            seq = row["seq"] or ""
            status = row["status"]
            if None in row or not ticket or not seq.isascii() or not seq.isdecimal() or status not in ("open", "closed"):
                raise ValueError(f"invalid event at line {reader.line_num}")
            number = int(seq)
            if number > 2**63 - 1:
                raise ValueError(f"sequence out of range at line {reader.line_num}")
            try:
                db.execute("INSERT INTO events VALUES (?,?,?)", (ticket, number, status))
            except sqlite3.IntegrityError as err:
                raise ValueError(f"duplicate sequence for {ticket} at line {reader.line_num}") from err
        query = Path(__file__).with_name("report.sql").read_text(encoding="utf-8")
        return [dict(row) for row in db.execute(query)]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("history", type=Path)
    args = parser.parse_args()
    try:
        with args.history.open(encoding="utf-8-sig", newline="") as stream:
            print(json.dumps(report(stream), indent=2))
    except (ValueError, OSError, csv.Error, sqlite3.Error) as err:
        parser.exit(2, f"Report failed: {err}\n")
