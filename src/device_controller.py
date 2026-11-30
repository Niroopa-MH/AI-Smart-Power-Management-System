"""Automated relay and device controller with Raspberry Pi GPIO support."""

try:
    import RPi.GPIO as GPIO  # type: ignore

    HAS_GPIO = True
except ImportError:
    GPIO = None
    HAS_GPIO = False


class DeviceController:
    """Controls smart relays for appliances with cooldown protection."""

    def __init__(self, relay_pin: int = 17, cooldown_steps: int = 1):
        self.relay_pin = relay_pin
        self.cooldown_steps = cooldown_steps
        self.current_state = "ON"
        self._steps_since_change = cooldown_steps
        self.switch_count = 0

        if HAS_GPIO:
            GPIO.setmode(GPIO.BCM)
            GPIO.setup(self.relay_pin, GPIO.OUT)

    def apply_state(self, target_state: str) -> str:
        """Apply target state ('OFF', 'ECO', 'ON') respecting cooldown hysteresis."""
        if target_state == self.current_state:
            self._steps_since_change += 1
            return self.current_state

        if self._steps_since_change < self.cooldown_steps:
            self._steps_since_change += 1
            return self.current_state

        self.current_state = target_state
        self._steps_since_change = 0
        self.switch_count += 1

        if HAS_GPIO:
            GPIO.output(self.relay_pin, GPIO.LOW if target_state == "OFF" else GPIO.HIGH)

        return self.current_state

    def cleanup(self) -> None:
        if HAS_GPIO:
            GPIO.cleanup(self.relay_pin)
