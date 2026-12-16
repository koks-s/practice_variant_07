from datetime import date
from models import Elevator, Technician, Maintenance
from patterns import CombinedSearch, AddressSearch, NumberSearch


elevators = []
technicians = []
maintenances = []
next_technician_id = 1
next_maintenance_id = 1


def get_elevator(id):
    for elevator in elevators:
        if elevator.id == id:
            return elevator
    raise ValueError('Ліфт з таким ID не знайдено.')


def get_technician(id):
    for technician in technicians:
        if technician.id == id:
            return technician
    raise ValueError('Майстра з таким ID не знайдено.')


def add_elevator(id, address, model):
    if any(elevator.id == id for elevator in elevators):
        raise ValueError('Ліфт з таким номером уже існує.')
    elevator = Elevator(id, address, model)
    elevators.append(elevator)
    return elevator


def add_technician(name):
    global next_technician_id
    technician = Technician(next_technician_id, name)
    technicians.append(technician)
    next_technician_id += 1
    return technician


def get_elevators():
    return list(elevators)


def get_technicians():
    return list(technicians)


def update_elevator(id, address, model):
    elevator = get_elevator(id)
    elevator.update(address, model)
    return elevator


def delete_elevator(id):
    elevator = get_elevator(id)
    if any(record.elevator.id == id for record in maintenances):
        raise ValueError('Не можна видалити ліфт із записами про обслуговування.')
    elevators.remove(elevator)



def get_maintenance(id):
    for record in maintenances:
        if record.id == id:
            return record
    raise ValueError('Обслуговування з таким ID не знайдено.')


def get_maintenances():
    return list(maintenances)


def schedule_maintenance(elevator_id, technician_id, planned_date):
    global next_maintenance_id
    elevator = get_elevator(elevator_id)
    technician = get_technician(technician_id)
    if not isinstance(planned_date, date):
        raise ValueError('Некоректна дата обслуговування.')
    if any(record.elevator.id == elevator_id and record.status != 'Завершено'
           for record in maintenances):
        raise ValueError('Ліфт уже має незавершене обслуговування.')
    record = Maintenance(next_maintenance_id, elevator, technician, planned_date)
    elevator.set_status('Заплановано')
    maintenances.append(record)
    next_maintenance_id += 1
    return record


def start_maintenance(id):
    record = get_maintenance(id)
    record.start()
    return record



def complete_maintenance(id, result):
    record = get_maintenance(id)
    record.complete(result)
    return record



def search_elevators(query, mode='1'):
    query = query.strip().casefold()
    if not query:
        raise ValueError('Пошуковий запит не може бути порожнім.')
    strategies = {'1': CombinedSearch(), '2': AddressSearch(), '3': NumberSearch()}
    if mode not in strategies:
        raise ValueError('Некоректний режим пошуку.')
    strategy = strategies[mode]
    return [e for e in elevators if strategy.matches(e, query)]


def filter_elevators(status):
    statuses = ('Доступний', 'Заплановано', 'На обслуговуванні')
    for value in statuses:
        if status.strip().casefold() == value.casefold():
            return [e for e in elevators if e.status == value]
    raise ValueError('Некоректний статус ліфта.')
