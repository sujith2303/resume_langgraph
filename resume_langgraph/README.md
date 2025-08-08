# Resume LangGraph (Header → Summary → Experience → Projects → Skills → Education → Achievements with critique loops)

This LangGraph application processes a resume end-to-end with critique loops per section:
- Header details (name, phone, email, links)
- Professional Summary
- Professional Experience
- Projects
- Skills
- Education
- Achievements

Each section is generated, critiqued, and revised until compliant or until max iterations are reached, then proceeds to the next section in the exact mandated sequence.

## Setup

1. Python 3.10+
2. Install deps:

```
pip install -r requirements.txt
```

3. Environment for Google Gemini (via LangChain):

```
# .env
GOOGLE_API_KEY=your_google_api_key
GEMINI_MODEL=gemini-1.5-flash   # optional (default)
TEMPERATURE=0.2                  # optional
```

## Run

You can pass raw text or file paths:

```
python run.py --jd jd.txt --resume resume.txt --instructions notes.txt --max-iters 3
```

Outputs final approved sections to stdout.

## Extend

- The routing strictly follows: header_details → professional_summary → professional_experience → projects_section → skills_section → education_section → achievements_section.
- To add more sections, mirror the pattern: generator node → critique → conditional routing to next.
