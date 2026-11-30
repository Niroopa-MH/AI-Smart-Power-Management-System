"""Simulated sensor and synthetic camera frame generator for PC testing."""

from dataclasses import dataclass
import numpy as np


@dataclass
class SensorReading:
    """Represents a single telemetry snapshot from power and environment sensors."""

    step: int
    hour: int
    voltage_v: float
    current_a: float
    power_w: float
    temperature_c: float
    ambient_light_lux: float
    true_occupied: bool


class SensorSimulator:
    """Generates realistic power, environmental, and synthetic video frame data."""

    def __init__(self, seed: int = 42, width: int = 320, height: int = 240):
        self.rng = np.random.default_rng(seed)
        self.width = width
        self.height = height
        self._bg_frame = np.full((height, width, 3), 120, dtype=np.uint8)

    def read_sensors(self, step: int, device_state: str = "ON") -> SensorReading:
        """Generate a synthetic sensor reading for a given simulation step."""
        hour = (8 + (step // 4)) % 24
        # Higher probability of occupancy during daytime/evening hours
        occ_prob = 0.78 if 8 <= hour <= 22 else 0.15
        occupied = bool(self.rng.random() < occ_prob)

        voltage = float(230.0 + self.rng.normal(0, 1.5))
        if device_state == "OFF":
            base_current = 0.05
        elif device_state == "ECO":
            base_current = 0.65 if occupied else 0.35
        else:  # ON
            base_current = 1.85 if occupied else 1.40

        current = max(0.02, float(base_current + self.rng.normal(0, 0.08)))
        power = round(voltage * current, 2)
        temperature = round(float(24.0 + (2.5 if occupied else 0.0) + self.rng.normal(0, 0.4)), 2)
        ambient_lux = round(
            max(10.0, float((350.0 if 7 <= hour <= 18 else 60.0) + self.rng.normal(0, 25.0))),
            1,
        )

        return SensorReading(
            step=step,
            hour=hour,
            voltage_v=round(voltage, 2),
            current_a=round(current, 3),
            power_w=power,
            temperature_c=temperature,
            ambient_light_lux=ambient_lux,
            true_occupied=occupied,
        )

    def generate_frame(self, occupied: bool) -> np.ndarray:
        """Create a synthetic BGR frame with or without a moving person silhouette."""
        noise = self.rng.integers(-6, 7, size=self._bg_frame.shape, dtype=np.int16)
        frame = np.clip(self._bg_frame.astype(np.int16) + noise, 0, 255).astype(np.uint8)

        if occupied:
            x = int(self.rng.integers(40, self.width - 80))
            y = int(self.rng.integers(30, self.height - 100))
            frame[y : y + 80, x : x + 45] = [40, 180, 75]
        return frame
