"""Message importance classifier skeleton."""

try:
    import torch
    from torch import nn
except ImportError:  # pragma: no cover - depends on optional local ML setup
    torch = None
    nn = None


if nn:

    class MessageImportanceClassifier(nn.Module):
        """Small starter classifier for message importance scoring."""

        def __init__(self, input_size: int = 384, hidden_size: int = 128) -> None:
            super().__init__()
            self.network = nn.Sequential(
                nn.Linear(input_size, hidden_size),
                nn.ReLU(),
                nn.Linear(hidden_size, 1),
                nn.Sigmoid(),
            )

        def forward(self, features: "torch.Tensor") -> "torch.Tensor":
            return self.network(features)

else:

    class MessageImportanceClassifier:
        """Placeholder used when PyTorch is not installed."""

        def __init__(self, *args, **kwargs) -> None:
            raise RuntimeError("Install torch to use MessageImportanceClassifier.")

