import json


def extract_ports(input_file, output_file):
    # Read the input JSON file
    with open(input_file, 'r') as f:
        data = json.load(f)

    # Extract all ListenPort values from the Configs array
    ports = [config['ListenPort'] for config in data['Configs']]

    # Create the output JSON structure
    output_data = {
        'ports': ports
    }

    # Write the output JSON file
    with open(output_file, 'w') as f:
        json.dump(output_data, f, indent=4)


# Example usage
if __name__ == "__main__":
    input_file = "gpsports.json"
    output_file = "ports.json"
    extract_ports(input_file, output_file)