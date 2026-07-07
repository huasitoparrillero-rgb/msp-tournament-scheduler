from matches import generar_categoria


class Category:

    def __init__(self, name, groups):
        self.name = name
        self.groups = groups
        self.matches = generar_categoria(name, groups)

    def total_groups(self):
        return len(self.groups)

    def total_matches(self):
        return len(self.matches)