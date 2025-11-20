class Country:
    def __init__(self, id, name, iso_code):
        self.id = id
        self.name = name
        self.iso_code = iso_code

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "iso_code": self.iso_code
        }