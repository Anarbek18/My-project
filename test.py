import requests
from token_service import  get_token

base_url = "https://api-ub-dev.kksd.kz"
url = f"{base_url}/dictionary/api/dictionary/calc_meth
"

def test_api():
    token= get_token()
    headers = {
        "Authorization":f"Bearer {token}",
        "Accept":"application/json"
    }
    response = requests.get(url,headers=headers)
    assert   response.status_code == 200, f"ошибка {response.status_code},{response.text}"
    data = response.json()

    assert data["code"] == "calc_meth"
    assert "calc_meth" in data.values()

    print(data)


if __name__ =="__main__":
    test_api()
