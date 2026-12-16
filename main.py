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


def main():
    print('Програму успішно запущено!')
    while True:
        show_menu()
        choice = input('Виберіть пункт меню: ').strip()
        try:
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
                else:
                    print('Видалення скасовано.')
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
            elif choice in ('7', '8', '9', '10', '11', '12'):
                print('Функція буде реалізована пізніше')
            else:
                print('Помилка! Неправильний пункт меню.')
        except ValueError as error:
            print('Помилка:', error)


if __name__ == '__main__':
    main()
