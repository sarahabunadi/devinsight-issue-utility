from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any
import joblib


@dataclass
class CategoryPredictor:
    pipeline: Any
    labels: list[str]
    model_path: Path

    @classmethod
    def load(cls, model_path: str | Path) -> "CategoryPredictor | None":
        path = Path(model_path)
        if not path.exists():
            return None
        try:
            payload = joblib.load(path)
        except Exception:
            return None

        if isinstance(payload, dict) and "pipeline" in payload:
            pipeline = payload["pipeline"]
            labels = list(payload.get("labels", []))
        else:
            pipeline = payload
            labels = list(getattr(pipeline, "classes_", []))
        return cls(pipeline=pipeline, labels=labels, model_path=path)

    def predict(self, text: str) -> tuple[str, float]:
        cleaned = (text or "").strip()
        if not cleaned:
            fallback = self.labels[0] if self.labels else "other"
            return fallback, 0.0

        pred = str(self.pipeline.predict([cleaned])[0])
        confidence = 0.0
        if hasattr(self.pipeline, "predict_proba"):
            probs = self.pipeline.predict_proba([cleaned])[0]
            confidence = round(float(max(probs)), 4)
        return pred, confidence
