import unittest
from models import Elevator
from datetime import date
import services


class TestModels(unittest.TestCase):
    def test_create_elevator(self):
        elevator = Elevator(1, 'Шевченка 10', 'Otis')
        self.assertEqual(elevator.id, 1)
        self.assertEqual(elevator.address, 'Шевченка 10')
        self.assertEqual(elevator.model, 'Otis')
        self.assertEqual(elevator.status, 'Доступний')

    def test_update_elevator(self):
        elevator = Elevator(1, 'Шевченка 10', 'Otis')
        elevator.update('Галицька 25', 'Kone')
        self.assertEqual(elevator.address, 'Галицька 25')
        self.assertEqual(elevator.model, 'Kone')


class TestServices(unittest.TestCase):
    def setUp(self):
        self.saved = (services.elevators, services.technicians, services.maintenances,
                      services.next_technician_id, services.next_maintenance_id)
        self.addCleanup(self.restore_data)
        services.elevators = []
        services.technicians = []
        services.maintenances = []
        services.next_technician_id = 1
        services.next_maintenance_id = 1
        services.add_elevator(1, 'Шевченка 10', 'Otis')
        services.add_technician('Іван Петренко')

    def restore_data(self):
        (services.elevators, services.technicians, services.maintenances,
         services.next_technician_id, services.next_maintenance_id) = self.saved

    def test_duplicate_elevator(self):
        with self.assertRaises(ValueError):
            services.add_elevator(1, 'Галицька 25', 'Kone')
        self.assertEqual(len(services.get_elevators()), 1)

    def test_invalid_transition(self):
        record = services.schedule_maintenance(1, 1, date(2026, 12, 20))
        with self.assertRaises(ValueError):
            services.complete_maintenance(record.id, 'Огляд виконано')
        self.assertEqual(record.status, 'Заплановано')
        self.assertEqual(record.elevator.status, 'Заплановано')
