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
#приемщик сд
def valid(token):
    url = "https://api-ub-dev.kksd.kz/econtract/api/demo/validation"
    headers = {    'Authorization': f'Bearer{token}',
                   'Accept':'application/json',
    }

    data = {
  "messageId": "ffd8ea96-24f3-405f-b3ee-e68c8e226184",
  "relatedMessageId": "fad8ea96-24f3-405f-73ee-e68c8e226188",
  "messageDateTime": "2025-01-22T09:25:04.715Z",
  "senderSystemCode": "contract",
  "senderServiceName": "SA",
  "data": {
    "providerCode": "021140000722",
    "consumerIinOrBin": "860413351197",
    "entrepreneurNameRu": "Аскар Шокимов",
    "entrepreneurNameKz": "Аскар Шокимов",
    "phones": [
      "77751162098"
    ],
    "consumerCategoryCode": "12",
    "bankCode": "KZT_BANK",
    "bik": "ABNAKZKX",
    "iik": "49385793874598375455",
    "kbe": 12,
    "penaltyAccrual": True,
    "individualPenaltyRate": "0.05",
    "multiplicityFactor": "1.0",
    "publicContract": True,
    "contractRegNumber": "test21-2024D-AG-5",
    "contractSigningDate": "2024-12-18",
    "consumingTypeCode": "consuming_types__2",
    "tariffScheduleCode": "tariff_schedules__1",
    "epdTypeCode": "electricity",
    "epdEmail": "example@domain.com",
    "epdPostalArCode": "postalcode123",
    "epdCadastral": "123-456-789",
    "realEstates": [
      {
        "arCode": "0201300719965900",
        "cadastralNumber": "21:318:027:915:44/А",
        "objectType": "Residential",
        "residentCount": 4,
        "electricStoveAvailability": False,
        "objectWithinCondominium": False,
        "objectIsCondominium": False,
        "requiredPower": 44,
        "allowedPowerFactor": 1,
        "installedPower": 50,
        "voltageLevelCode": "220",
        "tpOwnership": True,
        "consumptionMonth": 12,
        "powerLoss": 5,
        "currentCode": "rated_current__7",
        "serviceCode": "Bserv3",
        "meterDevices": [
          {
            "meterlessBilling": False,
            "volumeOfConsumptionStandard": 100,
            "unitOfMeasurement": "kWh",
            "counterCategoryCode": "meter_categories__2",
            "counterTypeCode": "tipsch_ee_4",
            "counterSerialNumber": "0080965",
            "ratedAmperageTransformer": "voltage_levels__8",
            "ratedPrimaryCircuit": "voltage_levels__8",
            "ratedSecondaryCircuit": "voltage_levels__8",
            "counterValue": 33,
            "counterManufactureDate": "2024-09-30",
            "meterInstallingDate": "2024-10-01",
            "inspectionDate": "2024-12-01",
            "groupMeterAvailability": True,
            "parentCounterSerialNumber": "11226",
            "balanceSheetOwnership": True,
            "currentTransformationCoefficient": 25.656,
            "voltageCoefficient": 14.567,
            "counterCoefficient": 14.567,
            "lineLossCoefficient": 14.5676,
            "powerFactor": 0.98,
            "seals": [
              {
                "sealNumber": "2"
              }
            ],
            "indications": [
              {
                "activeEnergyReception": 4,
                "activeEnergyOutput": 3,
                "reactiveEnergyReception": 2,
                "reactiveEnergyOutput": 33,
                "meterReadingDate": "2024-10-07"
              }
            ]
          }
        ]
      }
    ]
  }
}
    response =  requests.post(url,headers=headers,json=data).json()

    #print(f"Статус код: {response.status_code}")
    #print(f"Тело ответа: {response.text}")

if response.status_code==200:
        try:
            data = response.json()
            print(data)
        except requests.exceptions.JSONDecodeError:
            print(f"Ответ не в формате JSON. {response.text}")
        else:
            print(f"error:{response.json()}:{response.text}")

if __name__=="__main__":
    token = service()
    if token:
        valid(token)

