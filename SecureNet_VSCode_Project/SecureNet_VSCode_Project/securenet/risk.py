def calculate_risk(failures, threshold):
    likelihood = 1 if failures <= 1 else 2 if failures < threshold else 4
    impact = 3
    score = likelihood * impact
    level = "LOW" if score <= 5 else "MEDIUM" if score <= 10 else "HIGH" if score <= 15 else "CRITICAL"
    return {"likelihood": likelihood, "impact": impact, "risk_score": score, "risk_level": level}
