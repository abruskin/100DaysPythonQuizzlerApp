import requests

parameters={
    "amount": 10,
    "type": "boolean"
}
response=requests.request(url="https://opentdb.com/api.php", params=parameters, method="GET")

response.raise_for_status()
print(response.json())
question_data=response.json()["results"]
