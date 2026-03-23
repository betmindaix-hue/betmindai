import os
import torch
import torch.nn as nn
import torch.optim as optim
import pandas as pd


class GraphMatchModel(nn.Module):
    def __init__(self, input_dim):
        super().__init__()

        self.net = nn.Sequential(
            nn.Linear(input_dim, 128),
            nn.ReLU(),
            nn.Linear(128, 64),
            nn.ReLU(),
            nn.Linear(64, 3),
        )

    def forward(self, x):
        return self.net(x)


def get_dataset_path():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.abspath(
        os.path.join(current_dir, "..", "..", "..")
    )

    return os.path.join(
        project_root,
        "backend",
        "data",
        "graph_dataset.csv",
    )


def get_save_path():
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


def train():
    print("🚀 Graph model training başlıyor...")

    dataset_path = get_dataset_path()

    if not os.path.exists(dataset_path):
        raise Exception("Dataset bulunamadı. Önce build_graph_dataset.py çalıştır.")

    df = pd.read_csv(dataset_path)

    X = df.drop(columns=["target"]).values
    y = df["target"].values

    X_tensor = torch.tensor(X, dtype=torch.float32)
    y_tensor = torch.tensor(y, dtype=torch.long)

    model = GraphMatchModel(X.shape[1])

    optimizer = optim.Adam(model.parameters(), lr=0.001)
    criterion = nn.CrossEntropyLoss()

    epochs = 30

    for epoch in range(epochs):
        model.train()

        optimizer.zero_grad()

        outputs = model(X_tensor)
        loss = criterion(outputs, y_tensor)

        loss.backward()
        optimizer.step()

        print(f"Epoch {epoch+1}/{epochs} Loss: {loss.item():.4f}")

    save_path = get_save_path()
    torch.save(model, save_path)

    print(f"✅ Model kaydedildi: {save_path}")


if __name__ == "__main__":
    train()