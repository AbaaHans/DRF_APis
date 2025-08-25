import requests

ECOSCORE_GRADE = 'z'


def mock_open_food_facts_success(self, method, url):
    
    def mockey_json():
        return {
            'product': {
                'ecoscore_grade': ECOSCORE_GRADE
            }
        }

    response = requests.Response()
    response.status_code = 200
    response.json = mockey_json
    return response 