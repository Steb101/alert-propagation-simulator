from pathlib import Path

def _read_input_file_path() -> Path:
    """Reads the input file path from the standard input"""
    return Path(input())



def simulation_length(text):
    for line in text:
        if line.startswith("LENGTH"):
            length = int(line.split()[1])
            return length

def all_devices(text):
    devices = []
    for line in text:
        if line.startswith("DEVICE"):
            device = int(line.split()[1])
            devices.append(device)
    return devices



def main() -> None:
    """Runs the simulation program in its entirety"""
    input_file_path = _read_input_file_path()
    path = input_file_path
    with path.open(mode='r') as text:
        length = simulation_length(text)
        devices = all_devices(text)
    print(length)
    print(devices)





if __name__ == '__main__':
    main()