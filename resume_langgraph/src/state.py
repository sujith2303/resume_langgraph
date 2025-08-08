from typing import Dict, Literal, Optional, TypedDict


class ResumeState(TypedDict, total=False):
    # Inputs
    job_description: str
    resume: str
    custom_instructions: Optional[str]

    # Working vars
    temp_result: str
    feedback: Optional[str]

    # Outputs per section
    header: Optional[str]
    summary: Optional[str]
    experience: Optional[str]
    projects: Optional[str]
    skills: Optional[str]
    education: Optional[str]
    achievements: Optional[str]

    # Control
    current_section: Literal[
        "header",
        "summary",
        "experience",
        "projects",
        "skills",
        "education",
        "achievements",
        "done",
    ]
    critique_passed: bool
    iterations: Dict[str, int]
    max_iterations: int
