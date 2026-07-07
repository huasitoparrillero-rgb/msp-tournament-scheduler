class Tournament:

    def __init__(self):
        self.categories = []

    def add_category(self, category):
        self.categories.append(category)

    def get_categories(self):
        return self.categories

    def total_categories(self):
        return len(self.categories)

    def total_groups(self):
        return sum(c.total_groups() for c in self.categories)

    def total_matches(self):
        return sum(c.total_matches() for c in self.categories)