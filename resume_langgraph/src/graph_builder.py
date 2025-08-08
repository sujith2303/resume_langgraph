from langgraph.graph import StateGraph, END

from .state import ResumeState
from .nodes.header import header_details
from .nodes.summary import professional_summary
from .nodes.experience import professional_experience
from .nodes.projects import projects_section
from .nodes.skills import skills_section
from .nodes.education import education_section
from .nodes.achievements import achievements_section
from .nodes.critique import critique


def _route_after_critique(state: ResumeState) -> str:
    section = state.get("current_section", "header")
    passed = bool(state.get("critique_passed", False))

    if not passed:
        # Loop back to generator for the same section
        return {
            "header": "header_details",
            "summary": "professional_summary",
            "experience": "professional_experience",
            "projects": "projects_section",
            "skills": "skills_section",
            "education": "education_section",
            "achievements": "achievements_section",
        }.get(section, "header_details")

    # Passed: advance to next tool in the mandated sequence
    order = [
        "header",
        "summary",
        "experience",
        "projects",
        "skills",
        "education",
        "achievements",
    ]

    try:
        idx = order.index(section)
    except ValueError:
        return END

    if idx == len(order) - 1:
        return END

    return {
        "header": "professional_summary",
        "summary": "professional_experience",
        "experience": "projects_section",
        "projects": "skills_section",
        "skills": "education_section",
        "education": "achievements_section",
    }.get(section, END)


def build_graph() -> StateGraph:
    graph = StateGraph(ResumeState)

    graph.add_node("header_details", header_details)
    graph.add_node("professional_summary", professional_summary)
    graph.add_node("professional_experience", professional_experience)
    graph.add_node("projects_section", projects_section)
    graph.add_node("skills_section", skills_section)
    graph.add_node("education_section", education_section)
    graph.add_node("achievements_section", achievements_section)
    graph.add_node("critique", critique)

    graph.set_entry_point("header_details")

    # Edges: each generator → critique
    graph.add_edge("header_details", "critique")
    graph.add_edge("professional_summary", "critique")
    graph.add_edge("professional_experience", "critique")
    graph.add_edge("projects_section", "critique")
    graph.add_edge("skills_section", "critique")
    graph.add_edge("education_section", "critique")
    graph.add_edge("achievements_section", "critique")

    # Critique routes to next or loops back to generator
    graph.add_conditional_edges("critique", _route_after_critique)

    return graph
