from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, List, Optional

from .mock_llm import MockLocalAgent


@dataclass
class CrawlResult:
    signals: List[str]
    raw: Dict[str, Any]


class OmniSightAgentOrchestrator:
    """Single entry orchestrator.

    In a later phase this will be wired to crewAI + langgraph.
    For now, it provides a clean interface for app.py.
    """

    def __init__(self, llm: Optional[MockLocalAgent] = None):
        self.llm = llm or MockLocalAgent()

    def run(self, query: str, mode: str = "demo") -> Dict[str, Any]:
        mode = mode.lower().strip()
        if mode not in {"demo", "analyze", "crawl"}:
            raise ValueError(f"Unsupported mode: {mode}")

        # Mock crawl/collection layer
        crawl_result = self._mock_collect_signals(query)

        if mode in {"demo", "crawl"}:
            response = self.llm.answer(query, context={"signals": crawl_result.signals})
            return {
                "mode": mode,
                "query": query,
                "response_text": response.text,
                "meta": response.meta,
                "signals": crawl_result.signals,
            }

        # analyze mode: still return a structured payload for analytics module.
        return {
            "mode": mode,
            "query": query,
            "analysis_context": {
                "signals": crawl_result.signals,
                "industry_hint": self.llm.generate_plan(query)["industry_hint"],
            },
        }

    def _mock_collect_signals(self, query: str) -> CrawlResult:
        # Keep it deterministic-ish by deriving from query length.
        n = max(3, min(6, len(query) // 7))
        signals_pool = [
            "fiyat oynaklığı artıyor",
            "talep mevsimsellik gösteriyor",
            "rekabet yoğunlaşıyor",
            "müşteri edinimi maliyeti yükseliyor",
            "iade oranları değişken",
            "stok devir hızı iyileşiyor",
        ]
        # Simple deterministic selection
        signals = [signals_pool[(i * 3 + n) % len(signals_pool)] for i in range(n)]
        return CrawlResult(signals=signals, raw={"strategy": "mock"})

