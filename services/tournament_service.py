from models.tournament import Tournament


class TournamentService:

    def __init__(self):
        self.tournament = Tournament()

    def add_category(self, category):
        self.tournament.add_category(category)

    def get_categories(self):
        return self.tournament.get_categories()

    def total_categories(self):
        return self.tournament.total_categories()

    def total_groups(self):
        return self.tournament.total_groups()

    def total_matches(self):
        return self.tournament.total_matches()