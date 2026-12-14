"""Standalone portfolio reference; no trading, no real quotes, no network."""
from dataclasses import dataclass
from enum import Enum
import math

def valid_time(value):
    """Quote timestamps are finite, positive UTC seconds (bool is rejected)."""
    return type(value) in (int, float) and math.isfinite(value) and value > 0

def check_tolerance(value):
    """Grace period in seconds: finite and non-negative (bool rejected)."""
    if type(value) not in (int, float) or not math.isfinite(value) or value < 0:
        raise ValueError("invalid tolerance")
    return value

def valid_price(value):
    return type(value) in (int, float) and math.isfinite(value) and value > 0

class Outcome(str, Enum):
    PENDING = "PENDING"
    WIN = "WIN"
    LOSS = "LOSS"
    DRAW = "DRAW"
    UNRESOLVED = "UNRESOLVED"

@dataclass(frozen=True)
class Quote:
    market: str
    pair: str
    utc: int
    value: float

@dataclass
class Observation:
    id: str
    market: str
    pair: str
    horizon: int
    side: str
    entry: Quote
    outcome: Outcome = Outcome.PENDING
    exit: Quote | None = None

    def __post_init__(self):
        if self.side not in ("UP", "DOWN"):
            raise ValueError("WAIT is not an observation")
        if self.market not in ("OTC", "FOREX") or self.horizon not in (60, 120, 180, 300):
            raise ValueError("invalid market or horizon")
        if (self.market, self.pair) != (self.entry.market, self.entry.pair):
            raise ValueError("entry instrument mismatch")
        if not valid_price(self.entry.value):
            raise ValueError("invalid entry quote")
        if not valid_time(self.entry.utc):
            raise ValueError("invalid entry timestamp")

    @property
    def expiry(self):
        return self.entry.utc + self.horizon

    def observe(self, quote: Quote, tolerance=5):
        check_tolerance(tolerance)
        if self.outcome != Outcome.PENDING:
            return self.outcome
        if (quote.market, quote.pair) != (self.market, self.pair):
            return self.outcome
        # Invalid evidence never records an exit price or confirms an outcome.
        if not valid_price(quote.value) or not valid_time(quote.utc) or quote.utc < self.expiry:
            return self.outcome
        if quote.utc > self.expiry + tolerance:
            self.outcome = Outcome.UNRESOLVED
            return self.outcome
        self.exit = quote
        delta = (quote.value - self.entry.value) * (1 if self.side == "UP" else -1)
        self.outcome = Outcome.WIN if delta > 0 else Outcome.LOSS if delta < 0 else Outcome.DRAW
        return self.outcome

    def finish_without_evidence(self, now, tolerance=5):
        check_tolerance(tolerance)
        if not valid_time(now):
            return self.outcome
        if self.outcome == Outcome.PENDING and now > self.expiry + tolerance:
            self.outcome = Outcome.UNRESOLVED
        return self.outcome

if __name__ == "__main__":
    a=Observation("sample-a","OTC","PAIR-A",60,"UP",Quote("OTC","PAIR-A",1000,100))
    b=Observation("sample-b","OTC","PAIR-B",120,"DOWN",Quote("OTC","PAIR-B",1000,200))
    a.observe(Quote("OTC","PAIR-A",1060,101))
    b.observe(Quote("OTC","PAIR-B",1120,201))
    for item in (a,b):
        print(item.id,item.pair,item.expiry,item.outcome.value)
