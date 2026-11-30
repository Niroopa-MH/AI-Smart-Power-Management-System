"""Main entry point for the AI Smart Power Management System."""

import argparse
from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd

from src.device_controller import DeviceController
from src.ml_optimizer import PowerOptimizerModel
from src.sensor_simulator import SensorSimulator
from src.vision_detector import OccupancyDetector


def run_simulation(steps: int = 60, output_dir: str = "outputs") -> pd.DataFrame:
    """Run an end-to-end simulated monitoring and automation loop."""
    out_path = Path(output_dir)
    out_path.mkdir(parents=True, exist_ok=True)

    simulator = SensorSimulator(seed=42)
    detector = OccupancyDetector(min_motion_area=800)
    detector.set_background(simulator.generate_frame(occupied=False))

    optimizer = PowerOptimizerModel(random_state=42)
    accuracy = optimizer.train_on_synthetic_data()
    controller = DeviceController(cooldown_steps=1)

    records = []
    baseline_power_sum = 0.0
    managed_power_sum = 0.0

    for step in range(steps):
        reading = simulator.read_sensors(step, device_state=controller.current_state)
        frame = simulator.generate_frame(occupied=reading.true_occupied)
        detected_occupied, motion_area = detector.detect(frame)

        recommended = optimizer.predict_state(
            occupied=detected_occupied,
            hour=reading.hour,
            ambient_lux=reading.ambient_light_lux,
            temperature_c=reading.temperature_c,
            power_w=reading.power_w,
        )
        applied_state = controller.apply_state(recommended)

        # Baseline assumes device stays ON continuously (~380W average)
        baseline_w = 380.0
        baseline_power_sum += baseline_w
        managed_power_sum += reading.power_w

        records.append(
            {
                "step": step,
                "hour": reading.hour,
                "true_occupied": reading.true_occupied,
                "detected_occupied": detected_occupied,
                "motion_area": motion_area,
                "power_w": reading.power_w,
                "ambient_light_lux": reading.ambient_light_lux,
                "temperature_c": reading.temperature_c,
                "recommended_state": recommended,
                "applied_state": applied_state,
            }
        )

    df = pd.DataFrame(records)
    csv_path = out_path / "power_telemetry.csv"
    df.to_csv(csv_path, index=False)

    savings_pct = ((baseline_power_sum - managed_power_sum) / baseline_power_sum) * 100
    print(f"ML Optimizer Test Accuracy: {accuracy:.2%}")
    print(f"Total Relay Switches: {controller.switch_count}")
    print(f"Estimated Energy Savings vs Always-ON Baseline: {savings_pct:.1f}%")
    print(f"Telemetry saved to: {csv_path}")

    # Generate power usage chart
    fig, ax = plt.subplots(figsize=(9, 4))
    ax.plot(df["step"], df["power_w"], label="Managed Power (W)", color="#1f77b4")
    ax.axhline(380.0, linestyle="--", color="#d62728", label="Always-ON Baseline (380W)")
    ax.set_title("AI Smart Power Management: Real-Time Power Consumption")
    ax.set_xlabel("Simulation Step")
    ax.set_ylabel("Power (Watts)")
    ax.legend()
    ax.grid(alpha=0.3)
    chart_path = out_path / "power_consumption_chart.png"
    fig.tight_layout()
    fig.savefig(chart_path, dpi=150)
    plt.close(fig)
    print(f"Chart saved to: {chart_path}")

    controller.cleanup()
    return df


def main() -> None:
    parser = argparse.ArgumentParser(description="AI Smart Power Management System")
    parser.add_argument("--simulate", action="store_true", help="Run in PC simulation mode")
    parser.add_argument("--steps", type=int, default=60, help="Number of simulation steps")
    parser.add_argument("--output-dir", default="outputs", help="Output directory")
    args = parser.parse_args()

    if args.simulate or True:
        run_simulation(steps=args.steps, output_dir=args.output_dir)


if __name__ == "__main__":
    main()
