from dao.weather_condition_dao import WeatherConditionDAO

class WeatherConditionService:

    @staticmethod
    def get_all():
        return WeatherConditionDAO.get_all()

    @staticmethod
    def get_by_id(id):
        return WeatherConditionDAO.get_by_id(id)

    @staticmethod
    def create(data):
        return WeatherConditionDAO.insert(data["code"], data["description"], data.get("icon_url"))

    @staticmethod
    def update(id, data):
        WeatherConditionDAO.update(id, data["code"], data["description"], data.get("icon_url"))

    @staticmethod
    def delete(id):
        WeatherConditionDAO.delete(id)