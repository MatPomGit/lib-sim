"""Deterministic illustrative recovery model, not an empirical estimator."""
from dataclasses import dataclass, asdict
import math
import random

@dataclass(frozen=True)
class Scenario:
    name: str = "reference"
    seed: int = 42
    dt_s: float = 0.5
    steps: int = 160
    challenge: float = 0.65
    adaptation: float = 0.55
    noise: float = 0.03

    def __post_init__(self):
        if not isinstance(self.name, str) or not self.name or len(self.name) > 100:
            raise ValueError("invalid name")
        if type(self.seed) is not int or not 0 <= self.seed < 2**53:
            raise ValueError("invalid seed")
        if type(self.steps) is not int or not 2 <= self.steps <= 10000:
            raise ValueError("steps must be 2..10000")
        if type(self.dt_s) not in (int, float) or not 0.001 <= self.dt_s <= 60:
            raise ValueError("dt_s must be 0.001..60")
        for value in (self.challenge, self.adaptation, self.noise):
            if type(value) not in (int, float) or not 0 <= value <= 1:
                raise ValueError("parameters must be finite in [0, 1]")

def simulate(scenario: Scenario) -> dict:
    """Return one complete deterministic trace, with units and provenance."""
    rng = random.Random(scenario.seed)
    state = 0.2
    time_s, values = [], []
    for i in range(scenario.steps + 1):
        t = i * scenario.dt_s
        if i:
            target = 0.2 + 0.7 * scenario.challenge if t <= 25 else 0.2
            tau = 8 if t <= 25 else 27 - 20 * scenario.adaptation
            state += (target - state) * (-math.expm1(-scenario.dt_s / tau))
        measured = min(1.0, max(0.0, state + scenario.noise * rng.uniform(-1, 1)))
        time_s.append(t)
        values.append(measured)
    return {"name": scenario.name, "parameters": asdict(scenario),
            "x": time_s, "y": values}

def demo() -> dict:
    """Return portable plot data for two paired, synthetic conditions."""
    return {"schema_version": 1, "synthetic": True,
            "model": "illustrative-recovery-v1",
            "title": "Synthetic challenge and recovery",
            "x_label": "Time [s]", "y_label": "Model output [0–1]",
            "traces": [simulate(Scenario(name="Static", adaptation=0)),
                       simulate(Scenario(name="Adaptive", adaptation=0.8))]}
