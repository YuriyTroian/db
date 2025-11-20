class City:
    def __init__(self, id, country_id, name, is_coastal):
        self.id = id
        self.country_id = country_id
        self.name = name
        self.is_coastal = is_coastal

    def to_dict(self):
        return {
            "id": self.id,
            "country_id": self.country_id,
            "name": self.name,
            "is_coastal": self.is_coastal
        }