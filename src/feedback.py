def generate_feedback(matched, missing):

    matched = list(matched)
    missing = list(missing)

    if len(matched) == 0:
        return "Your resume lacks the required technical skills for this role. Add role-specific technologies."

    if len(missing) > len(matched):
        return f"You match some skills ({', '.join(matched)}), but you should add: {', '.join(missing[:5])}"

    if len(missing) == 0:
        return f"Excellent skill alignment. You match all required skills: {', '.join(matched)}"

    return f"Good profile. Improve by adding: {', '.join(missing[:5])}"
