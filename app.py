"""OmniSight - Multimodal Market Intelligence Agent (Skeleton)

This is an initial, modular entrypoint. It is intentionally lightweight so
OpenAI/API quota outages do not break the whole pipeline.

Next step after this skeleton is approved: implement real mock agent,
crewAI/langgraph orchestration, browser-use integration, and analytics hooks.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass


@dataclass
class AppConfig:
    query: str
    mode: str = "demo"  # demo | analyze | crawl
    headless: bool = True


def build_arg_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="OmniSight - Multimodal Market Intelligence Agent")
    p.add_argument("--query", required=True, help="User prompt / market intelligence request")
    p.add_argument("--mode", default="demo", choices=["demo", "analyze", "crawl"], help="Execution mode")
    p.add_argument("--headed", action="store_true", help="Run browser in headed mode")
    return p


def main() -> None:
    args = build_arg_parser().parse_args()
    cfg = AppConfig(query=args.query, mode=args.mode, headless=not args.headed)

    from src.agents.agent_orchestrator import OmniSightAgentOrchestrator
    from src.analytics.market_dashboard import (
        build_mock_timeseries,
        compute_correlations,
        compute_insight_table,
    )

    print("[OmniSight] Running...")
    print(f"  mode   : {cfg.mode}")
    print(f"  query  : {cfg.query}")
    print(f"  headless: {cfg.headless}")

    orchestrator = OmniSightAgentOrchestrator()
    payload = orchestrator.run(cfg.query, mode=cfg.mode)

    # demo/crawl: mock crawl signals -> analytics dashboard computations
    if cfg.mode in {"demo", "crawl"}:
        signals = payload.get("signals", [])
        df = build_mock_timeseries(signals=signals)
        insight_tbl = compute_insight_table(df)
        corr_df, top_desc = compute_correlations(df)

        print("\n[OmniSight] Signals")
        for s in signals:
            print(f"- {s}")

        print("\n[OmniSight] Analytics summary (head)")
        print(insight_tbl.head(10).to_string(index=False))

        print("\n[OmniSight] Correlations top pair(s)")
        print(" | ".join(top_desc) if top_desc else "(none)")

    print("\n[OmniSight] Done.")


if __name__ == "__main__":
    main()


