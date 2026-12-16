from datetime import date


class Elevator:
    def __init__(self, id: int, address: str, model: str):
        if type(id) is not int or id <= 0:
            raise ValueError('Номер ліфта має бути додатним цілим числом.')
        self.id = id
        self.update(address, model)
        self.status = 'Доступний'

    def update(self, address: str, model: str):
        if not address.strip() or not model.strip():
            raise ValueError('Адреса та модель не можуть бути порожніми.')
        self.address = address.strip()
        self.model = model.strip()

    def set_status(self, status: str):
        if status not in ('Доступний', 'Заплановано', 'На обслуговуванні'):
            raise ValueError('Некоректний статус ліфта.')
        self.status = status

    def __str__(self):
        return f'Ліфт №{self.id} | {self.address} | {self.model} | {self.status}'


class Technician:
    def __init__(self, id: int, name: str):
        if type(id) is not int or id <= 0 or not name.strip():
            raise ValueError('Некоректні дані майстра.')
        self.id = id
        self.name = name.strip()

    def __str__(self):
        return f'Майстер №{self.id} | {self.name}'


class Maintenance:
    def __init__(self, id: int, elevator: Elevator,
                 technician: Technician, planned_date: date):
        if type(id) is not int or id <= 0:
            raise ValueError('Некоректний номер запису.')
        if not isinstance(planned_date, date):
            raise ValueError('Некоректна дата.')
        self.id = id
        self.elevator = elevator
        self.technician = technician
        self.planned_date = planned_date
        self.status = 'Заплановано'
        self.result = ''

    def start(self):
        if self.status != 'Заплановано':
            raise ValueError('Розпочати можна лише заплановані роботи.')
        self.status = 'В процесі'
        self.elevator.set_status('На обслуговуванні')

    def complete(self, result: str):
        if self.status != 'В процесі':
            raise ValueError('Спочатку потрібно розпочати роботи.')
        if not result.strip():
            raise ValueError('Опис робіт не може бути порожнім.')
        self.result = result.strip()
        self.status = 'Завершено'
        self.elevator.set_status('Доступний')

    def __str__(self):
        return (f'Обслуговування №{self.id} | Ліфт №{self.elevator.id} | '
                f'Майстер: {self.technician.name} | '
                f'Дата: {self.planned_date:%d.%m.%Y} | '
                f'{self.status} | Результат: {self.result or "—"}')
