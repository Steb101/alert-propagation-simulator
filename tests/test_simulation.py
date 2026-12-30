import contextlib
import io
import unittest
from pathlib import Path

from Setup import alert_and_cancel, parse_text, propagation_rules, simulation_length
from project1 import run_simulation


SAMPLES = Path(__file__).resolve().parent.parent / "samples"


def simulate(text):
    lines = parse_text(text)
    output = io.StringIO()
    with contextlib.redirect_stdout(output):
        run_simulation(simulation_length(lines), propagation_rules(lines), alert_and_cancel(lines))
    return output.getvalue().splitlines()


class TestRunSimulation(unittest.TestCase):

    def check_sample(self, input_name, output_name):
        with (SAMPLES / input_name).open() as text:
            actual = simulate(text)
        self.assertEqual(actual, (SAMPLES / output_name).read_text().splitlines())

    def test_cancellation_follows_alert_around_ring(self):
        self.check_sample("sample_input.txt", "sample_output.txt")

    def test_alert_keeps_circulating_until_cancelled(self):
        self.check_sample("sample_input2.txt", "sample_output2.txt")

    def test_nothing_is_reported_after_end(self):
        output = simulate(["LENGTH 100", "PROPAGATE 1 2 150", "ALERT 1 Fire 0"])
        self.assertEqual(output, ["@0: #1 SENT ALERT TO #2: Fire", "@100: END"])

    def test_zero_delay_cycle_terminates(self):
        output = simulate(["LENGTH 1", "PROPAGATE 1 2 0", "PROPAGATE 2 1 0", "ALERT 1 Fire 0"])
        self.assertEqual(output[-1], "@1: END")

    def test_device_without_rule_receives_but_does_not_forward(self):
        output = simulate(["LENGTH 100", "PROPAGATE 1 2 10", "ALERT 1 Fire 0"])
        self.assertEqual(output, [
            "@0: #1 SENT ALERT TO #2: Fire",
            "@10: #2 RECEIVED ALERT FROM #1: Fire",
            "@100: END",
        ])


if __name__ == '__main__':
    unittest.main()
