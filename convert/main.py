grv = int(input('Введіть скіко гривень є: '))
rate = float(input('Який курс треба: '))
comission = float(input('Скіко гребе банк? '))
usd_total = grv / rate
usd_after = usd_total * (1 - comission / 100)
print(f"Маєш грошей: {usd_after:.2f}")