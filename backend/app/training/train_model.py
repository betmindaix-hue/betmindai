import os
from typing import List

try:
    import torch
    import torch.nn as nn
    import torch.optim as optim
    TORCH_AVAILABLE = True
except ImportError:
    TORCH_AVAILABLE = False

    # Define dummy classes to allow module to import when torch is missing
    class nn:
        class Module:
            pass
        class Sequential:
            pass
        class Linear:
            pass
        class ReLU:
            pass


# 🔥 BASİT GRAPH MODEL (MLP tabanlı placeholder)
if TORCH_AVAILABLE:
    class GraphMatchModel(nn.Module):
        def __init__(self, input_dim: int):
            super(GraphMatchModel, self).__init__()

            self.net = nn.Sequential(
                nn.Linear(input_dim, 64),
                nn.ReLU(),
                nn.Linear(64, 32),
                nn.ReLU(),
                nn.Linear(32, 3),  # home_win / draw / away_win
            )

        def forward(self, x):
            return self.net(x)
else:
    class GraphMatchModel:
        def __init__(self, input_dim: int):
            pass


# 🔥 MODEL SAVE PATH (KRİTİK)
def get_save_path() -> str:
    current_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.abspath(
        os.path.join(current_dir, "..", "..", "..")
    )

    save_dir = os.path.join(
        project_root,
        "ai_models",
        "saved_models",
    )

    os.makedirs(save_dir, exist_ok=True)

    return os.path.join(save_dir, "graph_model.pt")


# 🔥 FAKE DATA GENERATOR (yerine gerçek dataset bağlanacak)
def generate_dummy_data(num_samples: int = 1000):
    import random

    X: List[List[float]] = []
    y: List[int] = []

    for _ in range(num_samples):
        features = [
            random.uniform(1400, 1600),  # home elo
            random.uniform(1400, 1600),  # away elo
            random.uniform(-1, 1),       # form diff
            random.uniform(0.5, 2.5),    # home xg
            random.uniform(0.5, 2.5),    # away xg
            random.uniform(1.5, 3.5),    # odd home
            random.uniform(2.5, 4.0),    # odd draw
            random.uniform(2.5, 4.5),    # odd away
        ]

        # label: 0 away, 1 draw, 2 home
        label = random.choice([0, 1, 2])

        X.append(features)
        y.append(label)

    return X, y


class ModelTrainer:
    @staticmethod
    def train(dataset=None):
        print("🚀 Graph model training başlıyor...")

        if not TORCH_AVAILABLE:
            print("⚠️ Torch modülü eksik: Graph model training atlandı.")
            return None

        if dataset is None or len(dataset) == 0:
            X, y = generate_dummy_data(2000)
        else:
            X = [d['features'] for d in dataset]
            y = [d['label'] for d in dataset]

        X_tensor = torch.tensor(X, dtype=torch.float32)
        y_tensor = torch.tensor(y, dtype=torch.long)

        input_dim = len(X[0])

        model = GraphMatchModel(input_dim)

        criterion = nn.CrossEntropyLoss()
        optimizer = optim.Adam(model.parameters(), lr=0.001)

        epochs = 20

        for epoch in range(epochs):
            model.train()

            optimizer.zero_grad()

            outputs = model(X_tensor)
            loss = criterion(outputs, y_tensor)

            loss.backward()
            optimizer.step()

            if (epoch + 1) % 5 == 0:
                print(f"Epoch {epoch+1}/{epochs} - Loss: {loss.item():.4f}")

        return model

    @staticmethod
    def save_model(model, filename: str = "graph_model.pt"):
        if not TORCH_AVAILABLE or model is None:
            print("⚠️ Torch modülü eksik veya model yok: Model kaydedilmedi.")
            return

        # We ignore filename for now and use the existing get_save_path
        # to preserve original intent
        save_path = get_save_path()

        torch.save(model, save_path)

        print(f"✅ Graph model kaydedildi: {save_path}")


if __name__ == "__main__":
    model = ModelTrainer.train()
    ModelTrainer.save_model(model)