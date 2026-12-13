class MatchTracker:
    def __init__(self, team_name):
        self.team_name = team_name
        self.points = 0

    def record_win(self):
        self.points += 3

    def status(self):
        return f"{self.team_name}: {self.points} pts"

club = MatchTracker("Pune FC")
club.record_win()
print(club.status())  # Output: Pune FC: 3 pts
