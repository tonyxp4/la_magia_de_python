import requests

api= requests.get("https://economia.awesomeapi.com.br/json/last/USD-BRL").json()
Valor = float(api['USDBRL']['bid'])
Valor1 = float(api['USDBRL']['ask'])
print(f"valor de maximo a recber por $1 dolar agora sao R${Valor}\nvalor reias a comprar{Valor1}")