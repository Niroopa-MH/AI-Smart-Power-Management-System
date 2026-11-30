"""OpenCV-based occupancy and motion detector."""

import numpy as np

try:
    import cv2
except ImportError:  # pragma: no cover
    cv2 = None


class OccupancyDetector:
    """Detects room occupancy from camera frames using frame differencing."""

    def __init__(self, min_motion_area: int = 900, diff_threshold: int = 25):
        self.min_motion_area = min_motion_area
        self.diff_threshold = diff_threshold
        self._reference_gray = None

    def set_background(self, frame: np.ndarray) -> None:
        """Set the baseline background frame for comparison."""
        self._reference_gray = self._to_gray(frame)

    def detect(self, frame: np.ndarray) -> tuple[bool, int]:
        """Return (is_occupied, changed_pixel_area) for the given BGR frame."""
        gray = self._to_gray(frame)
        if self._reference_gray is None:
            self._reference_gray = gray
            return False, 0

        diff = np.abs(gray.astype(np.int16) - self._reference_gray.astype(np.int16))
        motion_mask = (diff > self.diff_threshold).astype(np.uint8) * 255

        if cv2 is not None:
            contours, _ = cv2.findContours(
                motion_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
            )
            max_area = max((cv2.contourArea(c) for c in contours), default=0)
            return max_area >= self.min_motion_area, int(max_area)

        changed_area = int(np.count_nonzero(motion_mask))
        return changed_area >= self.min_motion_area, changed_area

    @staticmethod
    def _to_gray(frame: np.ndarray) -> np.ndarray:
        if cv2 is not None:
            return cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        return np.mean(frame, axis=2).astype(np.uint8)
