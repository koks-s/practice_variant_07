from datetime import datetime
import services


def show_menu():
    print('\n========================================')
    print('Система обліку технічного обслуговування ліфтів')
    print('Варіант 7 | Курій Сергій | ІС-23-01')
    print('========================================')
    print('1. Додати ліфт')
    print('2. Переглянути всі ліфти')
    print('3. Редагувати ліфт')
    print('4. Видалити ліфт')
    print('5. Додати майстра')
    print('6. Переглянути майстрів')
    print('7. Запланувати обслуговування')
    print('8. Розпочати обслуговування')
    print('9. Завершити обслуговування')
    print('10. Історія обслуговування')
    print('11. Пошук ліфта')
    print('12. Фільтрація ліфтів')
    print('13. Переглянути ліфт за ID')
    print('14. Переглянути майстра за ID')
    print('0. Вихід')


def show_objects(objects, empty_message):
    if not objects:
        print(empty_message)
    else:
        for obj in objects:
            print(obj)


def read_id(prompt):
    try:
        id = int(input(prompt))
    except ValueError:
        raise ValueError('ID має бути додатним цілим числом.') from None
    if id <= 0:
        raise ValueError('ID має бути додатним цілим числом.')
    return id


def read_date():
    value = input('Введіть дату обслуговування (ДД.ММ.РРРР): ').strip()
    try:
        parsed = datetime.strptime(value, '%d.%m.%Y').date()
        if value != parsed.strftime('%d.%m.%Y'):
            raise ValueError
        return parsed
    except ValueError:
        raise ValueError('Некоректна дата. Використовуйте формат ДД.ММ.РРРР.') from None


def main():
    print('Програму успішно запущено!')
    while True:
        show_menu()
        try:
            choice = input('Виберіть пункт меню: ').strip()
            if choice == '0':
                print('Роботу програми завершено.')
                break
            elif choice == '1':
                id = read_id('Введіть номер ліфта: ')
                address = input('Введіть адресу: ')
                model = input('Введіть модель: ')
                elevator = services.add_elevator(id, address, model)
                print('Ліфт успішно додано:', elevator)
            elif choice == '2':
                show_objects(services.get_elevators(), 'Список ліфтів порожній.')
            elif choice == '3':
                id = read_id('Введіть ID ліфта: ')
                print('Поточні дані:', services.get_elevator(id))
                address = input('Введіть нову адресу: ')
                model = input('Введіть нову модель: ')
                elevator = services.update_elevator(id, address, model)
                print('Ліфт успішно оновлено:', elevator)
            elif choice == '4':
                id = read_id('Введіть ID ліфта: ')
                print(services.get_elevator(id))
                confirm = input('Підтвердити видалення? (так/ні): ').strip().lower()
                if confirm == 'так':
                    services.delete_elevator(id)
                    print('Ліфт успішно видалено.')
                elif confirm == 'ні':
                    print('Видалення скасовано.')
                else:
                    raise ValueError('Введіть так або ні.')
            elif choice == '5':
                name = input("Введіть ім'я та прізвище майстра: ")
                technician = services.add_technician(name)
                print('Майстра успішно додано:', technician)
            elif choice == '6':
                show_objects(services.get_technicians(), 'Список майстрів порожній.')
            elif choice == '13':
                print(services.get_elevator(read_id('Введіть ID ліфта: ')))
            elif choice == '14':
                print(services.get_technician(read_id('Введіть ID майстра: ')))
            elif choice == '7':
                show_objects(services.get_elevators(), 'Список ліфтів порожній.')
                elevator_id = read_id('Введіть ID ліфта: ')
                show_objects(services.get_technicians(), 'Список майстрів порожній.')
                technician_id = read_id('Введіть ID майстра: ')
                planned_date = read_date()
                record = services.schedule_maintenance(elevator_id, technician_id, planned_date)
                print('Обслуговування успішно заплановано:', record)
            elif choice == '8':
                records = services.get_maintenances()
                show_objects(records, 'Записів про обслуговування немає.')
                if records:
                    id = read_id('Введіть ID обслуговування: ')
                    record = services.start_maintenance(id)
                    print('Обслуговування розпочато:', record)
            elif choice == '9':
                records = services.get_maintenances()
                show_objects(records, 'Записів про обслуговування немає.')
                if records:
                    id = read_id('Введіть ID обслуговування: ')
                    result = input('Введіть результат робіт: ')
                    record = services.complete_maintenance(id, result)
                    print('Обслуговування завершено:', record)
            elif choice == '10':
                show_objects(services.get_maintenances(), 'Записів про обслуговування немає.')
            elif choice == '11':
                query = input('Введіть адресу або номер ліфта: ')
                mode = input('Режим (1 — всі поля, 2 — адреса, 3 — номер): ').strip()
                show_objects(services.search_elevators(query, mode), 'Збігів не знайдено.')
            elif choice == '12':
                status = input('Статус (Доступний / Заплановано / На обслуговуванні): ')
                show_objects(services.filter_elevators(status), 'Збігів не знайдено.')
            else:
                print('Помилка! Неправильний пункт меню.')
        except ValueError as error:
            print('Помилка:', error)
        except (EOFError, KeyboardInterrupt):
            print('\nРоботу програми завершено.')
            break


if __name__ == '__main__':
    main()
