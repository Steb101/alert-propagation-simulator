from Setup import _read_input_file_path, parse_text, simulation_length, all_devices, propagation_rules, alert_and_cancel



def run_simulation(length: int, rules: dict, alertcancel) -> None:
    # Main simulation function that processes alerts and cancellations.
    devices = len(rules)
    alert_events = []
    cancel_events = []
    print_lines = []
    active_messages = {device: None for device in rules.keys()}

    for action in alertcancel:
        device_id, event_type, message, delay = action
        if event_type == "ALERT":
            alert_events.append((delay, device_id, message, 0))
        else:
            cancel_events.append((delay, device_id, message, 0, True))

    alert_events.sort()
    cancel_events.sort()

    current_time = 0
    # Simulation loop runs until the specified length is reached.
    while current_time <= length:
        # Processing alert events.
        while alert_events and alert_events[0][0] <= current_time:
            _, sender, message, received_count = alert_events.pop(0)
            receiver, delay = rules[sender]

            if received_count < devices and active_messages[sender] != message:
                active_messages[sender] = message
                print_lines.append(f"@{current_time}: #{sender} SENT ALERT TO #{receiver}: {message}")
                print_lines.append(f"@{current_time + delay}: #{receiver} RECEIVED ALERT FROM #{sender}: {message}")
                alert_events.append((current_time + delay, receiver, message, received_count + 1))
                alert_events.sort()

        # Processing alert events.
        while cancel_events and cancel_events[0][0] <= current_time:
            _, sender, message, received_count, propagate = cancel_events.pop(0)
            receiver, delay = rules[sender]

            if received_count < devices and active_messages[sender] == message:
                active_messages[sender] = None
                print_lines.append(f"@{current_time}: #{sender} SENT CANCELLATION TO #{receiver}: {message}")
                print_lines.append(f"@{current_time + delay}: #{receiver} RECEIVED CANCELLATION FROM #{sender}: {message}")
                if propagate:
                    cancel_events.append((current_time + delay, receiver, message, received_count + 1, False))
                cancel_events.sort()

        current_time += 1

    print_lines.sort(key=lambda x: (int(x.split("@")[1].split(":")[0]), x.split(":")[1].strip()))
    for line in print_lines:
        print(line)

    print(f"@{length}: END")


def main() -> None:
    """Runs the simulation program in its entirety"""
    input_file_path = _read_input_file_path()
    path = input_file_path
    with path.open(mode='r') as text:
        lines = parse_text(text)
        length = simulation_length(lines)
        devices = all_devices(lines)
        rules = propagation_rules(lines)
        alertcancel = alert_and_cancel(lines)

    run_simulation(length, rules, alertcancel)






if __name__ == '__main__':
    main()