import unittest
from demo.observation import Observation, Quote, Outcome

class ObservationTests(unittest.TestCase):
    def create(self, pair="PAIR-A", market="OTC", horizon=60, side="UP"):
        return Observation(pair, market, pair, horizon, side, Quote(market,pair,1000,100))
    def test_independent_simultaneous(self):
        a=self.create();b=self.create("PAIR-B",side="DOWN")
        a.observe(Quote("OTC","PAIR-A",1060,101))
        self.assertEqual(b.outcome, Outcome.PENDING)
        b.observe(Quote("OTC","PAIR-B",1060,101))
        self.assertEqual((a.outcome,b.outcome),(Outcome.WIN,Outcome.LOSS))
    def test_horizons(self):
        a=self.create(horizon=60);b=self.create(horizon=120)
        self.assertEqual(a.observe(Quote("OTC","PAIR-A",1060,100)),Outcome.DRAW)
        self.assertEqual(b.observe(Quote("OTC","PAIR-A",1060,100)),Outcome.PENDING)
    def test_market_isolation(self):
        a=self.create()
        self.assertEqual(a.observe(Quote("FOREX","PAIR-A",1060,110)),Outcome.PENDING)
    def test_wait_rejected(self):
        with self.assertRaises(ValueError):self.create(side="WAIT")
    def test_late_evidence(self):
        a=self.create()
        self.assertEqual(a.observe(Quote("OTC","PAIR-A",1066,110)),Outcome.UNRESOLVED)
        self.assertIsNone(a.exit)
    def test_missing_evidence(self):
        self.assertEqual(self.create().finish_without_evidence(1066),Outcome.UNRESOLVED)
    def test_terminal_outcome_immutable(self):
        a=self.create()
        a.observe(Quote("OTC","PAIR-A",1060,101))
        self.assertEqual(a.observe(Quote("OTC","PAIR-A",1061,99)),Outcome.WIN)

class TimeContractTests(unittest.TestCase):
    """Entry/exit timestamps must be finite positive UTC seconds; tolerance is 5 s."""
    BAD = (float("nan"), float("inf"), float("-inf"), 0, -1, True)
    def make(self, t=1000):
        return Observation("t", "OTC", "PAIR-A", 60, "UP", Quote("OTC", "PAIR-A", t, 100))
    def test_invalid_entry_time_rejected(self):
        for bad in self.BAD:
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                self.make(bad)
    def test_invalid_exit_time_ignored(self):
        for bad in self.BAD:
            with self.subTest(bad=bad):
                o = self.make()
                self.assertEqual(o.observe(Quote("OTC", "PAIR-A", bad, 101)), Outcome.PENDING)
                self.assertIsNone(o.exit)
                self.assertEqual(o.observe(Quote("OTC", "PAIR-A", 1060, 101)), Outcome.WIN)
    def test_invalid_exit_price_ignored(self):
        for bad in (float("nan"), float("inf"), 0, -1):
            with self.subTest(bad=bad):
                o = self.make()
                self.assertEqual(o.observe(Quote("OTC", "PAIR-A", 1060, bad)), Outcome.PENDING)
                self.assertIsNone(o.exit)
    def test_tolerance_boundaries(self):
        cases = ((1059, Outcome.PENDING), (1060, Outcome.WIN), (1065, Outcome.WIN), (1066, Outcome.UNRESOLVED))
        for t, expected in cases:
            with self.subTest(t=t):
                o = self.make()
                self.assertEqual(o.observe(Quote("OTC", "PAIR-A", t, 101)), expected)
                self.assertEqual(o.exit is not None, expected == Outcome.WIN)
    def test_finish_without_evidence_boundaries(self):
        self.assertEqual(self.make().finish_without_evidence(1065), Outcome.PENDING)
        self.assertEqual(self.make().finish_without_evidence(1066), Outcome.UNRESOLVED)
        for bad in (float("nan"), float("inf")):
            self.assertEqual(self.make().finish_without_evidence(bad), Outcome.PENDING)

    def test_invalid_tolerance_rejected(self):
        for bad in (float("nan"), float("inf"), -1, True, "5"):
            with self.subTest(bad=bad):
                o = self.make()
                with self.assertRaises(ValueError):
                    o.observe(Quote("OTC", "PAIR-A", 1060, 101), tolerance=bad)
                with self.assertRaises(ValueError):
                    o.finish_without_evidence(1066, tolerance=bad)
                self.assertEqual(o.outcome, Outcome.PENDING)

if __name__ == "__main__": unittest.main()
