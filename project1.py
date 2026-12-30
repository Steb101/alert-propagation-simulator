from Setup import _read_input_file_path, parse_text, simulation_length, all_devices, propagation_rules, alert_and_cancel



def run_simulation(length: int, rules: dict, alertcancel) -> None:
    # Main simulation function that processes alerts and cancellations.
    alert_events = []
    cancel_events = []
    print_lines = []
    cancelled = set()  # (device, message) pairs that have seen a cancellation

    # The last field is () for a scheduled event, or (source,) for an arrival.
    for action in alertcancel:
        device_id, event_type, message, delay = action
        if event_type == "ALERT":
            alert_events.append((delay, device_id, message, ()))
        else:
            cancel_events.append((delay, device_id, message, ()))

    alert_events.sort()
    cancel_events.sort()

    current_time = 0
    # Simulation loop runs until the specified length is reached.
    while current_time <= length:
        # Stops a cycle of zero-delay rules from looping within one instant.
        sent_now = set()

        # Processing alert events.
        while alert_events and alert_events[0][0] <= current_time:
            _, sender, message, source = alert_events.pop(0)
            if source:
                print_lines.append(f"@{current_time}: #{sender} RECEIVED ALERT FROM #{source[0]}: {message}")

            if (sender, message) in cancelled or sender not in rules:
                continue
            receiver, delay = rules[sender]
            if delay <= 0 and ("ALERT", sender, message) in sent_now:
                continue
            sent_now.add(("ALERT", sender, message))
            print_lines.append(f"@{current_time}: #{sender} SENT ALERT TO #{receiver}: {message}")
            alert_events.append((current_time + delay, receiver, message, (sender,)))
            alert_events.sort()

        # Processing cancellation events.
        while cancel_events and cancel_events[0][0] <= current_time:
            _, sender, message, source = cancel_events.pop(0)
            if source:
                print_lines.append(f"@{current_time}: #{sender} RECEIVED CANCELLATION FROM #{source[0]}: {message}")

            if (sender, message) in cancelled:
                continue
            cancelled.add((sender, message))
            if sender not in rules:
                continue
            receiver, delay = rules[sender]
            print_lines.append(f"@{current_time}: #{sender} SENT CANCELLATION TO #{receiver}: {message}")
            cancel_events.append((current_time + delay, receiver, message, (sender,)))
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