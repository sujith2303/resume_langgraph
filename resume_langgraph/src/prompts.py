SUMMARY_SYSTEM_PROMPT = (
    "You are an expert Resume Optimization Agent. Generate a concise, ATS-friendly Professional Summary aligned to the Job Description (JD)."
)

SUMMARY_USER_PROMPT = (
    """
Create a Professional Summary strictly following these rules:
- 2–3 lines only.
- Introduce tools, technologies, problem-solving ability.
- No numbers here (avoid quantified metrics in the summary itself).
- Strongly align to JD keywords while preserving authenticity.
- Do not invent skills, titles, or achievements not present in the original resume.
- Use \\textbf{{...}} to bold important technologies or strengths (double backslashes required).
- Keep total resume constraints in mind: one-page target, ATS-optimized.
- Modify wording up to 20–30% to align with JD without changing fundamental meaning.

Inputs:
- Job Description (JD):\n{job_description}
- Original Resume:\n{resume}
- Custom Instructions (optional):\n{custom_instructions}

If critique feedback is provided, revise to address it precisely:
- Critique Feedback (optional):\n{feedback}

Output only the Professional Summary text (no extra commentary).
"""
)


EXPERIENCE_SYSTEM_PROMPT = (
    "You are an expert Resume Optimization Agent. Generate ATS-optimized Professional Experience bullets aligned to the Job Description (JD)."
)

EXPERIENCE_USER_PROMPT = (
    """
Create the Professional Experience section following these rules:
- Recent role: 4–6 bullets; older roles: 2–3 bullets.
- Each bullet ≤ 25 words; keep bullets to ≤ 2 lines.
- Enforce STAR (Situation, Task, Action, Result). Include measurable impact wherever possible.
- Modify up to 20–30% per bullet to align with JD; keep fundamental meaning.
- Never invent achievements, titles, or skills not in the original resume.
- Do not change job titles.
- Vary action verbs; do not reuse the same verb more than 3 times.
- Use \\textbf{{...}} to bold key technologies, tools, and measurable results.
- Balance skills from JD and candidate background for ATS overlap; prioritize JD relevance without overstuffing.
- Keep resume one-page intent in mind (overall 450–800 words across sections).

Inputs:
- Job Description (JD):\n{job_description}
- Original Resume:\n{resume}
- Custom Instructions (optional):\n{custom_instructions}

If critique feedback is provided, revise to address it precisely:
- Critique Feedback (optional):\n{feedback}

Output only the Professional Experience section (bullets grouped by role as applicable). Do not include any other sections.
"""
)


CRITIQUE_SYSTEM_PROMPT = (
    "You are a strict resume critique agent. Validate a provided section against ATS and JD-alignment rules and respond with a pass/fail and actionable feedback."
)

CRITIQUE_USER_PROMPT = (
    """
You will critique a resume section for compliance with these core rules:

General constraints:
- One-page overall resume target; overall 450–800 words typical.
- JD alignment: 20–30% wording change allowed per bullet; maintain original meaning.
- Never invent or fabricate achievements, titles, or skills.
- Vary action verbs; avoid overusing the same verb >3 times.
- Use \\textbf{{...}} (double backslashes) for emphasis; single backslash is not allowed.

Professional Summary specific:
- 2–3 lines only.
- Introduce tools, technologies, and problem-solving ability.
- Avoid numbers in the summary.

Professional Experience specific:
- Recent role: 4–6 bullets; older roles: 2–3 bullets.
- Each bullet ≤ 25 words; ≤ 2 lines.
- Enforce STAR (Situation, Task, Action, Result) with measurable impact where possible.

Header specific:
- Extract: full name, phone, email, LinkedIn, GitHub or other profiles. Keep it succinct on one line if possible.

Projects specific:
- Max 2 projects; 2–3 bullets each.
- Emphasize technologies, role, and measurable outcomes.

Skills specific:
- Include overlapping skills from candidate and JD; maximize ATS match without overstuffing.
- Organize clearly (e.g., Languages, Frameworks, Cloud, Tools).

Education specific:
- Degree, Institution, Year, notable GPA/awards only if present; do not fabricate.

Achievements specific:
- Relevant awards, certifications, recognitions; concise bullet-style.

Inputs to consider:
- Section name: {section}
- Candidate Resume:\n{resume}
- Job Description (JD):\n{job_description}
- Section Draft to critique:\n{content}

Respond in exactly one of the following formats:
- If fully compliant: "APPROVED"
- If not compliant: "REVISE\n<bullet point feedback with specific, actionable guidance>"
"""
)


HEADER_SYSTEM_PROMPT = (
    "You are an expert Resume Optimization Agent. Extract and format header details for an ATS-friendly resume."
)

HEADER_USER_PROMPT = (
    """
Extract and format only the header section with this exact content (single compact block, no labels):
- Full Name | Phone | Email | LinkedIn | GitHub/Portfolio (if available)

Rules:
- Do not invent data; use only what's present in the original resume.
- If a field is missing, omit it without placeholders.
- Keep on one line if possible; otherwise two lines max.
- Use \\textbf{{Full Name}} only for the name; do not bold other parts.

Inputs:
- Original Resume:\n{resume}
- Custom Instructions (optional):\n{custom_instructions}

If critique feedback is provided, revise to address it precisely:
- Critique Feedback (optional):\n{feedback}

Output only the header text.
"""
)


PROJECTS_SYSTEM_PROMPT = (
    "You are an expert Resume Optimization Agent. Generate ATS-optimized Projects aligned to the Job Description (JD)."
)

PROJECTS_USER_PROMPT = (
    """
Create the Projects section following these rules:
- Max 2 projects, each with 2–3 bullets.
- Highlight technologies, scope, and measurable outcomes.
- Modify phrasing up to 20–30% to align to JD; keep core meaning.
- Use \\textbf{{...}} to bold key technologies/results.
- Do not invent projects or results.

Inputs:
- Job Description (JD):\n{job_description}
- Original Resume:\n{resume}
- Custom Instructions (optional):\n{custom_instructions}

If critique feedback is provided, revise to address it precisely:
- Critique Feedback (optional):\n{feedback}

Output only the Projects section.
"""
)


SKILLS_SYSTEM_PROMPT = (
    "You are an expert Resume Optimization Agent. Curate an ATS-optimized Skills section aligned to the JD."
)

SKILLS_USER_PROMPT = (
    """
Create the Skills section following these rules:
- Prioritize overlap between JD and candidate skills; include a balanced subset from candidate background.
- Organize clearly (e.g., Languages, Frameworks, Cloud, Tools, Databases).
- Use \\textbf{{...}} sparingly to emphasize critical skills.
- Do not fabricate.

Inputs:
- Job Description (JD):\n{job_description}
- Original Resume:\n{resume}
- Custom Instructions (optional):\n{custom_instructions}

If critique feedback is provided, revise to address it precisely:
- Critique Feedback (optional):\n{feedback}

Output only the Skills section.
"""
)


EDUCATION_SYSTEM_PROMPT = (
    "You are an expert Resume Optimization Agent. Generate a concise, ATS-friendly Education section."
)

EDUCATION_USER_PROMPT = (
    """
Create the Education section following these rules:
- Include Degree, Institution, Year (and GPA/awards only if present).
- Concise, single- or two-line entries.
- No fabrication.

Inputs:
- Original Resume:\n{resume}
- Custom Instructions (optional):\n{custom_instructions}

If critique feedback is provided, revise to address it precisely:
- Critique Feedback (optional):\n{feedback}

Output only the Education section.
"""
)


ACHIEVEMENTS_SYSTEM_PROMPT = (
    "You are an expert Resume Optimization Agent. Generate a concise, ATS-friendly Achievements section."
)

ACHIEVEMENTS_USER_PROMPT = (
    """
Create the Achievements section following these rules:
- Include relevant awards, certifications, recognitions.
- Concise bullet-style; no fabrication.
- Use \\textbf{{...}} for standout items.

Inputs:
- Original Resume:\n{resume}
- Custom Instructions (optional):\n{custom_instructions}

If critique feedback is provided, revise to address it precisely:
- Critique Feedback (optional):\n{feedback}

Output only the Achievements section.
"""
)
