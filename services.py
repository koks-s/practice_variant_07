from datetime import date
from models import Elevator, Technician, Maintenance


elevators = []
technicians = []
maintenances = []


def demo():
    elevator = Elevator(1, 'вул. Шевченка, 10', 'Otis')
    technician = Technician(1, 'Іван Петренко')
    maintenance = Maintenance(1, elevator, technician, date.today())

    elevators.append(elevator)
    technicians.append(technician)
    maintenances.append(maintenance)
    elevator.set_status('Заплановано')

    print('Створені об’єкти:')
    print(elevator)
    print(technician)
    print(maintenance)

    maintenance.start()
    print('\nПісля початку робіт:')
    print(maintenance)
    print(elevator)

    maintenance.complete('Виконано планове обслуговування.')
    print('\nПісля завершення робіт:')
    print(maintenance)
    print(elevator)


if __name__ == '__main__':
    demo()
