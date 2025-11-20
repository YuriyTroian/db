from dao.city_dao import CityDAO

class CityService:

    @staticmethod
    def get_all():
        return CityDAO.get_all()

    @staticmethod
    def get_by_id(id):
        return CityDAO.get_by_id(id)

    @staticmethod
    def create(data):
        return CityDAO.insert(data["country_id"], data["name"], data.get("is_coastal", 0))

    @staticmethod
    def update(id, data):
        CityDAO.update(id, data["country_id"], data["name"], data.get("is_coastal", 0))

    @staticmethod
    def delete(id):
        CityDAO.delete(id)

    @staticmethod
    def get_by_country(country_id):
        return CityDAO.get_by_country(country_id)