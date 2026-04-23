def skill_match(job_soft, job_hard, user_soft, user_hard):
    #converting strings into sets
    job_soft_set = set(job_soft.lower().split(", ")) if job_soft else set()
    job_hard_set = set(job_hard.lower().split(", ")) if job_hard else set()

    user_soft_set = set(user_soft.lower().split(", ")) if user_soft else set()
    user_hard_set = set(user_hard.lower().split(", ")) if user_hard else set()

    #matches
    soft_match = job_soft_set.intersection(user_soft_set)
    hard_match = job_hard_set.intersection(user_hard_set)

    #missing
    soft_missing = job_soft_set - user_soft_set
    hard_missing = job_hard_set - user_hard_set

    #percentage for match
    soft_score = (len(soft_match) / len(job_soft_set)) *100 if job_soft_set else 0
    hard_score = (len(hard_match) / len(job_hard_set)) *100 if job_hard_set else 0 

    # weighted total, hard skills have a higher value then soft skills
    total_score = (soft_score * 0.4) + (hard_score * 0.6)

    return {
        "soft_match": soft_match,
        "hard_match": hard_match,
        "soft_missing": soft_missing,
        "hard_missing": hard_missing,
        "total_score": round(total_score, 1),
    }