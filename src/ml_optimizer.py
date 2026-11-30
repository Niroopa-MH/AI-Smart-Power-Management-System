"""ML-based power optimization model using scikit-learn."""

import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split


class PowerOptimizerModel:
    """Predicts optimal device power state ('OFF', 'ECO', 'ON') from context features."""

    STATES = ("OFF", "ECO", "ON")

    def __init__(self, random_state: int = 42):
        self.random_state = random_state
        self.model = RandomForestClassifier(
            n_estimators=80, max_depth=8, random_state=random_state
        )
        self._is_trained = False

    def train_on_synthetic_data(self, n_samples: int = 1200) -> float:
        """Train the classifier on realistic synthetic occupancy and sensor patterns."""
        rng = np.random.default_rng(self.random_state)
        occupied = rng.integers(0, 2, size=n_samples)
        hour = rng.integers(0, 24, size=n_samples)
        ambient_lux = rng.uniform(20, 450, size=n_samples)
        temperature_c = rng.uniform(18, 34, size=n_samples)
        power_w = rng.uniform(10, 500, size=n_samples)

        labels = []
        for occ, hr, lux, temp, pwr in zip(
            occupied, hour, ambient_lux, temperature_c, power_w
        ):
            if occ == 0:
                labels.append("OFF")
            elif lux > 260 and temp < 26.5 and pwr > 220:
                labels.append("ECO")
            elif 0 <= hr <= 5 and occ == 1 and lux < 100:
                labels.append("ECO")
            else:
                labels.append("ON")

        X = np.column_stack([occupied, hour, ambient_lux, temperature_c, power_w])
        y = np.array(labels)

        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=self.random_state, stratify=y
        )
        self.model.fit(X_train, y_train)
        self._is_trained = True
        return float(self.model.score(X_test, y_test))

    def predict_state(
        self,
        occupied: bool,
        hour: int,
        ambient_lux: float,
        temperature_c: float,
        power_w: float,
    ) -> str:
        """Recommend 'OFF', 'ECO', or 'ON' for the current environment."""
        if not self._is_trained:
            self.train_on_synthetic_data()
        features = np.array(
            [[int(occupied), hour, ambient_lux, temperature_c, power_w]]
        )
        return str(self.model.predict(features)[0])
