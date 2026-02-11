# skills.py

JOB_ROLE_SKILLS = {
    "python developer": [
        "python", "fastapi", "sql", "git", "api", "oop"
    ],
    "data analyst": [
        "python", "sql", "excel", "power bi", "data analysis", "statistics"
    ],
    "web developer": [
        "html", "css", "javascript", "react", "api", "git"
    ]
}


def analyze_skill_gap(resume_text: str, job_role: str):
    resume_text = resume_text.lower()

    required_skills = JOB_ROLE_SKILLS.get(job_role.lower(), [])
    matched_skills = []
    missing_skills = []

    for skill in required_skills:
        if skill in resume_text:
            matched_skills.append(skill)
        else:
            missing_skills.append(skill)

    match_percentage = int(
        (len(matched_skills) / len(required_skills)) * 100
    ) if required_skills else 0

    return {
        "job_role": job_role,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "skill_match_percentage": match_percentage,
        "explanation": (
            f"For the role '{job_role}', your resume matches "
            f"{len(matched_skills)} out of {len(required_skills)} required skills. "
            "Missing skills clearly explain why a resume may get rejected."
        )
    }
