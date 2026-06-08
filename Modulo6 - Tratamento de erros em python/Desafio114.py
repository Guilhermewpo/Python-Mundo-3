import requests

url = 'https://pudim.com.br/'
response = requests.get(url)

if response.ok:
    print('Esta funcionando')
else:
    print('Não funciona')