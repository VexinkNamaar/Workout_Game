def xp_to_next_level(level):
    # Example formula for XP needed to reach the next level
    return 125 * (level ** 2)

def total_xp_for_level(level):
    # Example formula for total XP needed to reach a certain level
    return sum(125 * (i ** 2) for i in range(1, level + 1))

def get_xp_progress(current_xp, level):
    total_xp = total_xp_for_level()
    xp_needed = xp_to_next_level()
    progress = (current_xp / xp_needed) * 100 if xp_needed > 0 else 0
    return min(progress, 100)  # Ensure progress does not exceed 100%

