"""Per-contact reply style model skeleton."""

try:
    import torch
    from torch import nn
except ImportError:  # pragma: no cover - depends on optional local ML setup
    torch = None
    nn = None


if nn:

    class ReplyStyleModel(nn.Module):
        """Starter model for learning compact style embeddings per contact."""

        def __init__(self, input_size: int = 384, embedding_size: int = 64) -> None:
            super().__init__()
            self.encoder = nn.Sequential(
                nn.Linear(input_size, 128),
                nn.ReLU(),
                nn.Linear(128, embedding_size),
            )

        def forward(self, features: "torch.Tensor") -> "torch.Tensor":
            return self.encoder(features)

else:

    class ReplyStyleModel:
        """Placeholder used when PyTorch is not installed."""

        def __init__(self, *args, **kwargs) -> None:
            raise RuntimeError("Install torch to use ReplyStyleModel.")

