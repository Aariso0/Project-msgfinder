"""Export trained PyTorch models to ONNX."""

from pathlib import Path


def export_to_onnx(model_path: str | Path, output_path: str | Path) -> Path:
    """Validate export paths and return the intended ONNX output path."""
    source = Path(model_path)
    target = Path(output_path)
    if not source.exists():
        raise FileNotFoundError(f"Model file not found: {source}")
    target.parent.mkdir(parents=True, exist_ok=True)
    return target


if __name__ == "__main__":
    print("Provide model loading code before running ONNX export.")

