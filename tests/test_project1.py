import unittest
from project1 import parse_text, simulation_length, all_devices, propagation_rules, alert_and_cancel

class TestSimulation(unittest.TestCase):

    def setUp(self):
        self.sample_text = [
            "LENGTH 6969",
            "DEVICE 1",
            "DEVICE 2",
            "PROPAGATE 1 2 690",
            "ALERT 1 ZALAND 0",
            "CANCEL 1 ZALAND 100"
        ]

    def test_parse_text(self):
        parsed_text = parse_text(self.sample_text)
        self.assertEqual(parsed_text, self.sample_text)

    def test_simulation_length(self):
        length = simulation_length(self.sample_text)
        self.assertEqual(length, 6969)

    def test_all_devices(self):
        devices = all_devices(self.sample_text)
        self.assertEqual(devices, [1, 2])

    def test_propagation_rules(self):
        rules = propagation_rules(self.sample_text)
        self.assertEqual(rules, {1: [2, 690]})

    def test_alert_and_cancel(self):
        alertcancel = alert_and_cancel(self.sample_text)
        self.assertEqual(alertcancel, [('1', 'ZALAND', 0), ('1', 'ZALAND', 100)])


if __name__ == '__main__':
    unittest.main()