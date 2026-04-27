import os
import json

with open("config.json", "r", encoding="utf-8") as file:
    config = json.load(file)

mode = input('Що робимо 1 робота, 2 автотести: ')
if mode == '1':
    print('Запускаємо додатки для роботи')
    apps = config["mode_1"]
    for app in apps:
        try:
            print(f"Запускаємо {app}")
            os.startfile(app)
        except FileNotFoundError:
            print(f"Файл не знайдено : {app} ")
        except OSError as e:
            print(f"Помилка при запуску {app}: {e}")
elif mode == '2':
    print('Запускаємо автотести')
    apps = config["mode_2"]
    for app in apps:
        try:
            print(f"Запускаємо {app}")
            os.startfile(app)
        except FileNotFoundError:
            print(f"Файл не знайдено : {app} ")
        except OSError as e:
            print(f"Помилка при запуску {app}: {e}")
else:
    print('Невідомий режим')