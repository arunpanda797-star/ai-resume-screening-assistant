"""Skill vocabulary and lightweight extraction helpers."""

SKILL_GROUPS = {
    "Programming": ["python", "java", "javascript", "typescript", "c++", "c#", "go", "ruby", "php"],
    "Web & APIs": ["html", "css", "react", "angular", "vue", "node.js", "django", "flask", "fastapi", "rest api", "graphql"],
    "Data": ["sql", "mysql", "postgresql", "mongodb", "pandas", "numpy", "power bi", "tableau", "excel"],
    "AI & ML": ["machine learning", "deep learning", "scikit-learn", "tensorflow", "pytorch", "nlp", "langchain", "generative ai", "openai"],
    "Cloud & DevOps": ["aws", "azure", "gcp", "docker", "kubernetes", "jenkins", "terraform", "github actions", "ci/cd", "linux"],
    "Testing & Tools": ["pytest", "unittest", "selenium", "playwright", "postman", "git", "github", "jira"],
}

def extract_skills(text: str) -> list[str]:
    """Return known skills found in text, using case-insensitive whole-phrase matching."""
    haystack = f" {text.lower()} "
    found = []
    for group_skills in SKILL_GROUPS.values():
        for skill in group_skills:
            needle = skill.lower()
            # Phrase boundary check avoids matching 'go' inside 'good'.
            import re
            pattern = r"(?<![a-z0-9+#])" + re.escape(needle) + r"(?![a-z0-9+#])"
            if re.search(pattern, haystack):
                found.append(skill)
    return sorted(set(found), key=str.lower)

def group_skills(skills: list[str]) -> dict[str, list[str]]:
    return {
        group: [skill for skill in skills if skill in group_skills]
        for group, group_skills in SKILL_GROUPS.items()
        if any(skill in group_skills for skill in skills)
    }
