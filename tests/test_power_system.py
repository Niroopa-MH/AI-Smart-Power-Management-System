"""Unit tests for AI Smart Power Management System."""

import unittest

from src.device_controller import DeviceController
from src.ml_optimizer import PowerOptimizerModel
from src.sensor_simulator import SensorSimulator
from src.vision_detector import OccupancyDetector


class TestPowerManagementSystem(unittest.TestCase):
    def test_vision_detector_identifies_occupancy(self):
        sim = SensorSimulator(seed=7)
        detector = OccupancyDetector(min_motion_area=800)
        detector.set_background(sim.generate_frame(occupied=False))

        empty_occ, _ = detector.detect(sim.generate_frame(occupied=False))
        busy_occ, area = detector.detect(sim.generate_frame(occupied=True))

        self.assertFalse(empty_occ)
        self.assertTrue(busy_occ)
        self.assertGreaterEqual(area, 800)

    def test_ml_optimizer_turns_off_when_unoccupied(self):
        model = PowerOptimizerModel(random_state=42)
        acc = model.train_on_synthetic_data()
        self.assertGreater(acc, 0.90)

        state = model.predict_state(
            occupied=False, hour=14, ambient_lux=300.0, temperature_c=25.0, power_w=350.0
        )
        self.assertEqual(state, "OFF")

    def test_device_controller_cooldown(self):
        ctrl = DeviceController(cooldown_steps=2)
        # First switch allowed because initial _steps_since_change == cooldown_steps
        self.assertEqual(ctrl.apply_state("OFF"), "OFF")
        # Immediate switch blocked by cooldown
        self.assertEqual(ctrl.apply_state("ON"), "OFF")
        self.assertEqual(ctrl.apply_state("ON"), "OFF")
        # Now cooldown elapsed
        self.assertEqual(ctrl.apply_state("ON"), "ON")


if __name__ == "__main__":
    unittest.main()
