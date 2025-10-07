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

if __name__=="__main__":
    service()