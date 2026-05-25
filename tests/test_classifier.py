from neural_network.training.data_loader import load_jsonl


def test_missing_training_file_returns_empty_list(tmp_path) -> None:
    assert load_jsonl(tmp_path / "missing.jsonl") == []

