"""Incremental fine-tuning entry point."""

from neural_network.training.train import train


def finetune(samples_path: str = "data/processed/training_samples.jsonl") -> int:
    """Run the starter fine-tune path using the current training loader."""
    return train(samples_path)


if __name__ == "__main__":
    count = finetune()
    print(f"Loaded {count} samples for fine-tuning.")

