from datetime import date
import services


def main():
    addresses = ['Шевченка 10', 'Галицька 25', 'Шевченка 30', 'Мазепи 8',
                 'Незалежності 5', 'Галицька 40', 'Коновальця 12', 'Січових Стрільців 9']
    for number, address in enumerate(addresses, 1):
        services.add_elevator(number, address, 'Otis')
    technician = services.add_technician('Іван Петренко')
    services.schedule_maintenance(2, technician.id, date(2026, 12, 20))
    record = services.schedule_maintenance(4, technician.id, date(2026, 12, 20))
    services.start_maintenance(record.id)
    for query in ('ШЕВЧЕНКА', '6', 'невідома адреса'):
        print(f'Пошук {query}: {[e.id for e in services.search_elevators(query)]}')
    print(f'Стратегія адреси: {[e.id for e in services.search_elevators("ШЕВЧЕНКА", "2")]}')
    print(f'Стратегія номера: {[e.id for e in services.search_elevators("6", "3")]}')
    for status in ('Доступний', 'Заплановано', 'На обслуговуванні'):
        print(f'Фільтр {status}: {[e.id for e in services.filter_elevators(status)]}')


if __name__ == '__main__':
    main()
