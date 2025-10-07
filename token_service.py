import requests
_token_cache = None # глобальная переменная

def get_token():
    global _token_cache
    if _token_cache: # если уже есть токен-вернуть
        return _token_cache

    url = 'https://sso.kksd.kz/realms/main/protocol/openid-connect/token'
    data = {
        'username': 'userub@kus.kz',
        'password': 'user123',
        'client_id': 'admin-cli',
        'grant_type': 'password'
    }
    response = requests.post(url, data)
    if response.status_code == 200:
        _token_cache = response.json().get('access_token')
        print("токен сохранен в кэш")
        return  _token_cache
    else:
        raise  RuntimeError(f"ошибка получения токена:{response.status_code}")