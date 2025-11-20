from dao.country_dao import CountryDAO

class CountryService:

    @staticmethod
    def get_all():
        return CountryDAO.get_all()

    @staticmethod
    def get_by_id(id):
        return CountryDAO.get_by_id(id)

    @staticmethod
    def create(data):
        return CountryDAO.insert(data["name"], data["iso_code"])

    @staticmethod
    def update(id, data):
        CountryDAO.update(id, data["name"], data["iso_code"])

    @staticmethod
    def delete(id):
        CountryDAO.delete(id)