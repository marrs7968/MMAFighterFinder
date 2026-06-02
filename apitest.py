import requests

headers = {'x-apisports-key': '8a73ec4cb06ca7e59d949d9b6ae7b0b1'}

r = requests.get('https://v1.mma.api-sports.io/fights', 
                 headers=headers,
                 params={'fighter': '333',
                         'season': '2024'})
print(r.json())

r = requests.get('https://v1.mma.api-sports.io/fighters',
                 headers=headers,
                 params={'search': 'Usman'})
print(r.json())