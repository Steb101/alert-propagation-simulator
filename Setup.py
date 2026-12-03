from pathlib import Path


def _read_input_file_path() -> Path:
    # Function to read the path of the input file from the user input
    return Path(input())



def parse_text(text):
    # Function to parse the lines of the input text, filtering out comments and empty lines
    info = []
    for line in text:
        if line[0] != '#':
            if line.strip() != '':
                info.append(line)
    return info



def simulation_length(text):
    # Function to extract the simulation length from the input text.
    for line in text:
        if line.startswith("LENGTH"):
            length = int(line.split()[1])
            return length



def all_devices(text):
    # Function to gather all device IDs from the input text.
    devices = []
    for line in text:
        if line.startswith("DEVICE"):
            device = int(line.split()[1])
            devices.append(device)
    return devices



def propagation_rules(text):
    # Function to parse propagation rules from the input text into a dictionary.
    rules = {}
    for line in text:
        if line.startswith("PROPAGATE"):
            sender, receiver, delay = map(int, line.split()[1:])
            rules[sender] = [receiver, delay]
    return rules



def alert_and_cancel(text):
    # Function to parse alert and cancellation events from the input text.
    lis = []
    for line in text:
        if line.startswith('ALERT') or line.startswith('CANCEL'):
            event_type = line.split()[0]
            device_id = int(line.split()[1])
            message = line.split()[2]
            delay = int(line.split()[3])
            lis.append((device_id, event_type, message, delay))
    return lis
