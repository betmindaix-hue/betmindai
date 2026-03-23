from typing import Dict, Any


try:
    import torch
    import torch.nn.functional as F
    from torch import nn
    from torch_geometric.data import Data
    from torch_geometric.nn import GCNConv, global_mean_pool

    TORCH_AVAILABLE = True
except ImportError:
    torch = None
    F = None
    nn = None
    Data = None
    GCNConv = None
    global_mean_pool = None
    TORCH_AVAILABLE = False


if TORCH_AVAILABLE:
    class GraphMatchNet(nn.Module):
        def __init__(self, input_dim: int, hidden_dim: int = 32, output_dim: int = 3):
            super().__init__()

            self.conv1 = GCNConv(input_dim, hidden_dim)
            self.conv2 = GCNConv(hidden_dim, hidden_dim)
            self.fc1 = nn.Linear(hidden_dim, 32)
            self.fc2 = nn.Linear(32, output_dim)

        def forward(self, x, edge_index, batch):
            x = self.conv1(x, edge_index)
            x = F.relu(x)

            x = self.conv2(x, edge_index)
            x = F.relu(x)

            x = global_mean_pool(x, batch)

            x = self.fc1(x)
            x = F.relu(x)

            x = self.fc2(x)

            return x


class GraphMatchModel:
    LABEL_MAP = {
        0: "draw",
        1: "home_win",
        2: "away_win",
    }

    def __init__(self, input_dim: int = 6):
        self.input_dim = input_dim
        self.model = GraphMatchNet(input_dim=input_dim) if TORCH_AVAILABLE else None

    def is_available(self) -> bool:
        return TORCH_AVAILABLE and self.model is not None

    def build_graph(self, match_data: Dict[str, Any]):
        if not self.is_available():
            raise RuntimeError("GraphMatchModel dependencies are not installed")

        home_features = match_data.get("home_features", [1.0, 1.0, 1500, 0.5, 0.5, 0.0])
        away_features = match_data.get("away_features", [1.0, 1.0, 1500, 0.5, 0.5, 0.0])

        x = torch.tensor(
            [home_features, away_features],
            dtype=torch.float,
        )

        edge_index = torch.tensor(
            [
                [0, 1],
                [1, 0],
            ],
            dtype=torch.long,
        )

        batch = torch.tensor([0, 0], dtype=torch.long)

        return Data(x=x, edge_index=edge_index, batch=batch)

    def predict_proba(self, match_data: Dict[str, Any]) -> Dict[str, float]:
        if not self.is_available():
            return {
                "draw": 0.33,
                "home_win": 0.34,
                "away_win": 0.33,
            }

        self.model.eval()
        graph = self.build_graph(match_data)

        with torch.no_grad():
            logits = self.model(
                graph.x,
                graph.edge_index,
                graph.batch,
            )
            probs = F.softmax(logits, dim=1)[0]

        return {
            "draw": round(float(probs[0]), 4),
            "home_win": round(float(probs[1]), 4),
            "away_win": round(float(probs[2]), 4),
        }

    def predict(self, match_data: Dict[str, Any]) -> Dict[str, Any]:
        probabilities = self.predict_proba(match_data)

        best_market = max(probabilities, key=probabilities.get)
        confidence = int(probabilities[best_market] * 100)

        if confidence >= 75:
            risk = "low"
        elif confidence >= 60:
            risk = "medium"
        else:
            risk = "high"

        result = {
            "prediction_text": best_market,
            "confidence_score": confidence,
            "risk_level": risk,
            "probabilities": probabilities,
        }

        if not self.is_available():
            result["model_source"] = "fallback"
            result["model_note"] = "torch/torch_geometric not installed"

        return result