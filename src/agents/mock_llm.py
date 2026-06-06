from __future__ import annotations

import hashlib
import json
import random
import re
from dataclasses import dataclass
from typing import Any, Dict, List, Optional


@dataclass
class MockLLMResponse:
    text: str
    meta: Dict[str, Any]


class MockLocalAgent:
    """Local/mock LLM layer.

    Goal:
    - No external API dependency.
    - Deterministic-ish outputs for consistent demos.
    - Produces structured JSON where useful.
    """

    def __init__(self, seed: int = 42):
        self.seed = seed

    def _stable_rng(self, prompt: str) -> random.Random:
        h = hashlib.sha256(prompt.encode("utf-8")).hexdigest()
        v = int(h[:8], 16)
        return random.Random(v ^ self.seed)

    def generate_plan(self, query: str) -> Dict[str, Any]:
        rng = self._stable_rng(query)
        industries = ["e-commerce", "fintech", "healthcare", "logistics", "retail"]
        industry = industries[rng.randrange(0, len(industries))]

        steps = [
            "Collect signals (mocked) from recent sources",
            "Extract entities (companies, products, regions)",
            "Compute basic stats & trends",
            "Summarize actionable insights",
        ]

        return {
            "industry_hint": industry,
            "steps": steps,
            "confidence": round(0.62 + rng.random() * 0.25, 2),
        }

    def extract_keywords(self, query: str, top_k: int = 8) -> List[str]:
        # Lightweight keywording without heavy NLP deps.
        tokens = re.findall(r"[A-Za-z0-9ğüşıöçĞÜŞİÖÇ]+", query)
        tokens = [t.lower() for t in tokens]
        stop = {
            "ve",
            "ile",
            "the",
            "and",
            "or",
            "for",
            "with",
            "to",
            "of",
            "in",
            "on",
            "a",
            "an",
            "at",
            "by",
        }
        tokens = [t for t in tokens if t not in stop and len(t) >= 3]
        uniq: List[str] = []
        seen = set()
        for t in tokens:
            if t not in seen:
                uniq.append(t)
                seen.add(t)
        return uniq[:top_k]

    def answer(self, query: str, context: Optional[Dict[str, Any]] = None) -> MockLLMResponse:
        context = context or {}
        rng = self._stable_rng(query + json.dumps(context, sort_keys=True))

        plan = self.generate_plan(query)
        keywords = self.extract_keywords(query)

        # Generate a concise, demo-friendly Turkish/English mixed insight.
        industries = ["B2B", "B2C", "marketplace", "subscription", "enterprise"]
        segment = industries[rng.randrange(0, len(industries))]

        signals = context.get("signals", [])
        if not signals:
            signals = [
                "fiyat oynaklığı artıyor",
                "talep mevsimsellik gösteriyor",
                "rekabet yoğunlaşıyor",
            ]

        text = (
            f"[Mock Local Agent] Segment: {segment}\n"
            f"Industry hint: {plan['industry_hint']} (confidence {plan['confidence']})\n"
            f"Keywords: {', '.join(keywords)}\n\n"
            "Key signals:\n"
            + "\n".join([f"- {s}" for s in signals[:3]])
            + "\n\n"
            "Suggested actions:\n"
            "- Fiyat & stok metriklerini haftalık izleyin\n"
            "- 2 veri kaynağından (fiyat + talep) korelasyon çıkarın\n"
            "- Segment bazlı A/B test planlayın"
        )

        meta = {
            "industry_hint": plan["industry_hint"],
            "confidence": plan["confidence"],
            "keywords": keywords,
        }
        return MockLLMResponse(text=text, meta=meta)

