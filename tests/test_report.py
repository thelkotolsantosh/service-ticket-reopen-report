from io import StringIO
import unittest
from report import report


def run(rows):
    return report(StringIO("ticket,seq,status\n" + rows))


class ReportTests(unittest.TestCase):
    def test_numeric_order(self):
        self.assertEqual(run("A,10,open\nA,2,closed\n"), [
            dict(ticket="A", closures=1, reopens=1, current_status="open")])

    def test_repeated_snapshots(self):
        self.assertEqual(run("A,1,closed\nA,2,closed\n")[0]["closures"], 1)

    def test_independent_histories(self):
        rows = run("A,1,open\nB,1,closed\nB,2,open\n")
        self.assertEqual([(r["ticket"], r["reopens"]) for r in rows], [("B", 1), ("A", 0)])

    def test_duplicate(self):
        with self.assertRaisesRegex(ValueError, "duplicate"):
            run("A,1,open\nA,01,closed\n")

    def test_bad_rows(self):
        for row in ["A,-1,open", "A,1,pending", ",1,closed", "A,0,open,extra"]:
            with self.subTest(row=row), self.assertRaises(ValueError):
                run(row)

    def test_empty(self):
        self.assertEqual(run(""), [])
