def hiring_verdict(final_score, semantic_score, skill_coverage):
    """
    Human-like hiring decision
    """

    # convert to %
    f = final_score * 100
    s = semantic_score * 100
    k = skill_coverage

    # STRONG MATCH
    if k >= 80 and s >= 55:
        return "🟢 STRONG MATCH"

    # GOOD MATCH
    if k >= 60 and s >= 45:
        return "🟡 GOOD MATCH"

    # SKILL MATCH BUT DOMAIN WEAK
    if k >= 70 and s < 45:
        return "🟠 TRAINABLE CANDIDATE"

    # SEMANTIC MATCH BUT MISSING SKILLS
    if k < 50 and s >= 60:
        return "🟣 POTENTIAL BUT UPSKILLING NEEDED"

    return "🔴 LOW MATCH"
