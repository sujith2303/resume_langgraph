import argparse
import os
from pathlib import Path
from dotenv import load_dotenv

from src.graph_builder import build_graph
from src.state import ResumeState


def _read_text(value: str) -> str:
    p = Path(value)
    if p.exists() and p.is_file():
        return p.read_text(encoding="utf-8")
    return value


def main():
    load_dotenv()

    parser = argparse.ArgumentParser(description="Run resume LangGraph (full sequence with critique loops)")
    parser.add_argument("--jd", required=True, help="Job Description text or path to file")
    parser.add_argument("--resume", required=True, help="Resume text or path to file")
    parser.add_argument("--instructions", default="", help="Custom instructions text or path to file")
    parser.add_argument("--max-iters", type=int, default=3, help="Max critique iterations per section")

    args = parser.parse_args()

    jd_text = _read_text(args.jd)
    resume_text = _read_text(args.resume)
    instructions_text = _read_text(args.instructions) if args.instructions else ""

    app = build_graph().compile()

    initial_state: ResumeState = {
        "job_description": jd_text,
        "resume": resume_text,
        "custom_instructions": instructions_text,
        "current_section": "header",
        "iterations": {},
        "max_iterations": int(args.max_iters),
    }

    final_state = app.invoke(initial_state)

    print("\n==== Header ====")
    print(final_state.get("header", "<no header>"))

    print("\n==== Professional Summary ====")
    print(final_state.get("summary", "<no summary>"))

    print("\n==== Professional Experience ====")
    print(final_state.get("experience", "<no experience>"))

    print("\n==== Projects ====")
    print(final_state.get("projects", "<no projects>"))

    print("\n==== Skills ====")
    print(final_state.get("skills", "<no skills>"))

    print("\n==== Education ====")
    print(final_state.get("education", "<no education>"))

    print("\n==== Achievements ====")
    print(final_state.get("achievements", "<no achievements>"))


if __name__ == "__main__":
    main()
