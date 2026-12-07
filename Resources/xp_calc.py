class XP_Calc():
    def __init__(self, level):
        self.level = level

    def xp_to_next_level(self):
        # Example formula for XP needed to reach the next level
        return 125 * (self.level ** 2)

    def total_xp_for_level(self):
        # Example formula for total XP needed to reach a certain level
        return sum(125 * (i ** 2) for i in range(1, self.level + 1))

    def get_xp_progress(self, current_xp):
        total_xp = self.total_xp_for_level()
        xp_needed = self.xp_to_next_level()
        progress = (current_xp / xp_needed) * 100 if xp_needed > 0 else 0
        return min(progress, 100)  # Ensure progress does not exceed 100%

    