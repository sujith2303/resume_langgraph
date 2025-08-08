from typing import Dict
from langchain_core.messages import SystemMessage, HumanMessage

from ..prompts import SKILLS_SYSTEM_PROMPT, SKILLS_USER_PROMPT
from ..state import ResumeState
from .llm_factory import make_llm


_llm = None

def _get_llm():
    global _llm
    if _llm is None:
        _llm = make_llm()
    return _llm


def skills_section(state: ResumeState) -> Dict:
    llm = _get_llm()
    job_description = state.get("job_description", "")
    resume = state.get("resume", "")
    custom_instructions = state.get("custom_instructions", "")
    feedback = state.get("feedback", "") if state.get("current_section") == "skills" else ""

    messages = [
        SystemMessage(content=SKILLS_SYSTEM_PROMPT),
        HumanMessage(
            content=SKILLS_USER_PROMPT.format(
                job_description=job_description,
                resume=resume,
                custom_instructions=custom_instructions,
                feedback=feedback,
            )
        ),
    ]

    result = llm.invoke(messages)
    content = result.content.strip()

    return {
        "temp_result": content,
        "current_section": "skills",
    }
