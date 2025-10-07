

import requests
import pytest

def service():
    url = 'https://sso.kksd.kz/realms/main/protocol/openid-connect/token'

    data = {
        'username': 'userub@kus.kz',
        'password': 'user123',
        'client_id': 'admin-cli',
        "grant_type": 'password'

    }

    response = requests.post(url, data=data)

    if response.status_code == 200:
        token = response.json().get('access_token')
        print(f"получен токен:{token}")
        return token
    else:
        print(f'fail request:{response.status_code}')
        return None
# FL service
def   get_data_with_token(token):
    if token is None:
        print("Токен не получен, нельзя выполнить GET-запрос.")
        return
    url = 'https://api-ub-dev.kksd.kz/fl/api/v1/persons'
    headers ={
        'Authorization':f'Bearer {token}'
    }
    response = requests.get(url, headers=headers)

    if response.status_code == 200:

        data1 = response.json()

        print(f"Status ФЛ:{response.status_code}")

    else:
        print(f"ошибка в запросе get FL:{response.status_code} - {response.text}")
# UL service
def   get_ul(token):
    if token is None:
        print("Токен не получен, нельзя выполнить GET-запрос.")
        return
    url = 'https://api-ub-dev.kksd.kz/ul/api/v1/organizations'
    headers ={
        'Authorization':f'Bearer {token}'
    }
    response = requests.get(url, headers=headers)

    if response.status_code == 200:

        data1 = response.json()

        print(f"Status ЮЛ:{response.status_code}")

    else:
        print(f"ошибка в запросе get Ul:{response.status_code} - {response.text}")
# AR service
def   get_ar(token):
    if token is None:
        print("Токен не получен, нельзя выполнить GET-запрос.")
        return
    url = 'https://api-ub-dev.kksd.kz/ar/api/objects?parentId=13'
    headers ={
        'Authorization':f'Bearer {token}'
    }
    response = requests.get(url, headers=headers)

    if response.status_code == 200:

        data1 = response.json()

        print(f"Status AR:{response.status_code}")

    else:
        print(f"ошибка в запросе get AR:{response.status_code} - {response.text}")

# dictionary
def   get_dic(token):
    if token is None:
        print("Токен не получен, нельзя выполнить GET-запрос.")
        return
    url = 'https://api-ub-dev.kksd.kz/dictionary-service/api/dictionary'
    headers ={
        'Authorization':f'Bearer {token}'
    }
    response = requests.get(url, headers=headers)

    if response.status_code == 200:

        data1 = response.json()

        print(f"Status dictionary:{response.status_code}")

    else:
        print(f"ошибка в запросе get dictionary:{response.status_code} - {response.text}")
#Auth
def   get_auth(token):
    if token is None:
        print("Токен не получен, нельзя выполнить GET-запрос.")
        return
    url = 'https://api-ub-dev.kksd.kz/auth/api/modules/list'
    headers ={
        'Authorization':f'Bearer {token}'
    }
    response = requests.get(url, headers=headers)

    if response.status_code == 200:

        data1 = response.json()

        print(f"Status Auth:{response.status_code}")

    else:
        print(f"ошибка в запросе get Auth:{response.status_code} - {response.text}")
#Provider
def   get_provider(token):
    if token is None:
        print("Токен не получен, нельзя выполнить GET-запрос.")
        return
    url = 'https://api-ub-dev.kksd.kz/provider/api/providers?code=PROVIDER_1'
    headers ={
        'Authorization':f'Bearer {token}'
    }
    response = requests.get(url, headers=headers)

    if response.status_code == 200:

        data1 = response.json()

        print(f"Status Provider:{response.status_code}")

    else:
        print(f"ошибка в запросе get Provider:{response.status_code} - {response.text}")
if __name__=="__main__":
    token = service()
    if token:
        get_data_with_token(token)
        get_ul(token)
        get_ar(token)
        get_dic(token)
        get_auth(token)
        get_provider(token)