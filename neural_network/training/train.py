"""Full training run entry point."""

from pathlib import Path

from neural_network.training.data_loader import load_jsonl


def train(samples_path: str = "data/processed/training_samples.jsonl") -> int:
    """Load training samples and return the number available for training."""
    samples = load_jsonl(Path(samples_path))
    return len(samples)


if __name__ == "__main__":
    count = train()
    print(f"Loaded {count} training samples.")

