class Match:

    def __init__(self, category, group, team1, team2):
        self.category = category
        self.group = group
        self.team1 = team1
        self.team2 = team2

        self.day = None
        self.time = None
        self.court = None

    def __repr__(self):
        return f"{self.team1} vs {self.team2}"