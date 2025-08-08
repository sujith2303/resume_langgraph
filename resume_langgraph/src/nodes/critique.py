from typing import Dict
from langchain_core.messages import SystemMessage, HumanMessage

from ..prompts import CRITIQUE_SYSTEM_PROMPT, CRITIQUE_USER_PROMPT
from ..state import ResumeState
from .llm_factory import make_llm


APPROVED_TOKEN = "APPROVED"
REVISE_TOKEN = "REVISE"


_llm = None

def _get_llm():
    global _llm
    if _llm is None:
        _llm = make_llm()
    return _llm


def _parse_critique_response(text: str) -> Dict[str, str]:
    normalized = text.strip()
    if normalized.strip().upper() == APPROVED_TOKEN:
        return {"status": "approved", "feedback": ""}
    if normalized.upper().startswith(REVISE_TOKEN):
        feedback = normalized[len(REVISE_TOKEN) :].strip("\n ")
        return {"status": "revise", "feedback": feedback}
    return {"status": "revise", "feedback": normalized}


def critique(state: ResumeState) -> Dict:
    llm = _get_llm()
    section = state.get("current_section", "summary")
    job_description = state.get("job_description", "")
    resume = state.get("resume", "")
    draft = state.get("temp_result", "")

    messages = [
        SystemMessage(content=CRITIQUE_SYSTEM_PROMPT),
        HumanMessage(
            content=CRITIQUE_USER_PROMPT.format(
                section=section,
                resume=resume,
                job_description=job_description,
                content=draft,
            )
        ),
    ]

    result = llm.invoke(messages)
    parsed = _parse_critique_response(result.content)

    iterations = dict(state.get("iterations", {}))
    iterations.setdefault(section, 0)

    next_state: Dict = {"iterations": iterations}

    if parsed["status"] == "approved":
        if section == "header":
            next_state.update({"header": draft, "feedback": "", "critique_passed": True})
        elif section == "summary":
            next_state.update({"summary": draft, "feedback": "", "critique_passed": True})
        elif section == "experience":
            next_state.update({"experience": draft, "feedback": "", "critique_passed": True})
        elif section == "projects":
            next_state.update({"projects": draft, "feedback": "", "critique_passed": True})
        elif section == "skills":
            next_state.update({"skills": draft, "feedback": "", "critique_passed": True})
        elif section == "education":
            next_state.update({"education": draft, "feedback": "", "critique_passed": True})
        elif section == "achievements":
            next_state.update({"achievements": draft, "feedback": "", "critique_passed": True})
        else:
            next_state.update({"critique_passed": True, "feedback": ""})
    else:
        iterations[section] = iterations.get(section, 0) + 1
        max_iterations = int(state.get("max_iterations", 3))

        if iterations[section] >= max_iterations:
            # Accept current draft to avoid infinite loops
            if section == "header":
                next_state.update({"header": draft})
            elif section == "summary":
                next_state.update({"summary": draft})
            elif section == "experience":
                next_state.update({"experience": draft})
            elif section == "projects":
                next_state.update({"projects": draft})
            elif section == "skills":
                next_state.update({"skills": draft})
            elif section == "education":
                next_state.update({"education": draft})
            elif section == "achievements":
                next_state.update({"achievements": draft})
            next_state.update({
                "feedback": "Max iterations reached; auto-accepting current draft.",
                "critique_passed": True,
            })
        else:
            next_state.update({
                "feedback": parsed.get("feedback", "Please revise per rules."),
                "critique_passed": False,
            })

    return next_state
