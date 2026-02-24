import csv
import os
from pathlib import Path

# Настройка Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'shop.settings')

import django

django.setup()

from api.models import PickupPoint, Product, User

# Путь к папке с данными
BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "static"


def import_products():
    file_path = os.path.join(DATA_PATH, 'products.csv')

    with open(file_path, 'r', encoding='utf-8-sig') as file:
        reader = csv.DictReader(file, delimiter=';')
        count = 0

        for row in reader:
            # Пропускаем пустые строки
            if not row['Артикул'] or not row['Артикул'].strip():
                continue

            # Проверяем, существует ли уже такой товар
            if Product.objects.filter(sku=row['Артикул']).exists():
                continue

            Product.objects.create(
                sku=row['Артикул'],
                name=row['Наименование товара'],
                unit=row['Единица измерения'] or 'шт.',
                price=row['Цена'] or 0,
                supplier=row['Поставщик'] or '',
                manufacturer=row['Производитель'] or '',
                category=row['Категория товара'] or '',
                discount=int(row['Действующая скидка'] or 0),
                quantity=int(row['Кол-во на складе'] or 0),
                description=row['Описание товара'] or '',
            )
            count += 1

    print(f'Импортировано товаров: {count}')


def import_pickup_points():
    file_path = os.path.join(DATA_PATH, 'pickup_points.csv')

    with open(file_path, 'r', encoding='utf-8-sig') as file:
        count = 0

        for line in file:
            line = line.strip()
            if not line:
                continue

            # Формат: индекс, город, улица, дом
            parts = line.split(',')
            if len(parts) < 3:
                continue

            postal_code = parts[0].strip()
            city = parts[1].strip().replace('г.', '').replace('г.', '').strip()
            street = parts[2].strip().replace('ул.', '').strip()
            house = parts[3].strip() if len(parts) > 3 else ''

            PickupPoint.objects.create(
                postal_code=postal_code,
                city=city,
                street=street,
                house=house,
            )
            count += 1

    print(f'Импортировано пунктов выдачи: {count}')


def import_users():
    file_path = os.path.join(DATA_PATH, 'users.csv')

    with open(file_path, 'r', encoding='utf-8-sig') as file:
        reader = csv.DictReader(file, delimiter=';')
        count = 0

        for row in reader:
            # Пропускаем пустые строки
            login = row.get('Логин', '') or row.get('Логин (Email)', '')
            if not login or not login.strip():
                continue

            # Определяем роль
            role_text = row.get('Роль сотрудника', '').lower()
            if 'админ' in role_text:
                role = 'admin'
            elif 'менеджер' in role_text:
                role = 'manager'
            else:
                role = 'client'

            username = login.split('@')[0]

            # Проверяем, существует ли
            if User.objects.filter(username=username).exists():
                continue

            user = User.objects.create_user(
                username=username,
                email=login,
                password=row.get('Пароль', '') or 'password123',
                role=role,
            )

            # Устанавливаем ФИО
            fio = row.get('ФИО', '').split()
            if len(fio) >= 1:
                user.last_name = fio[0]
            if len(fio) >= 2:
                user.first_name = fio[1]
            user.save()

            count += 1

    print(f'Импортировано пользователей: {count}')


if __name__ == '__main__':
    print('Начинаю импорт данных...\n')

    import_products()
    import_pickup_points()
    import_users()

    print('\nИмпорт завершен!')
