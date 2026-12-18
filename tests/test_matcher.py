from matcher import analyze_match

def test_matcher_finds_overlap():
    resume = "Python developer with Django, REST API, SQL and Docker project experience."
    job = "Looking for Python, Django, REST API, SQL and Docker skills."
    result = analyze_match(resume, job)
    assert result["score"] > 0
    assert {"python", "django", "rest api", "sql", "docker"}.issubset(set(result["matched_skills"]))

def test_matcher_reports_missing_skill():
    result = analyze_match("Python and SQL developer", "Python, SQL and Kubernetes required")
    assert "kubernetes" in result["missing_skills"]
