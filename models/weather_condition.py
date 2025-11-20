class WeatherCondition:
    def __init__(self, id, code, description, icon_url):
        self.id = id
        self.code = code
        self.description = description
        self.icon_url = icon_url

    def to_dict(self):
        return {
            "id": self.id,
            "code": self.code,
            "description": self.description,
            "icon_url": self.icon_url
        }