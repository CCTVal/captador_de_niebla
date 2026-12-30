import argparse
import requests
import json

parser = argparse.ArgumentParser(description='Send commands to the fog collector')
parser.add_argument('--command', '-c', type=str, default='a0', help='Command to send')
args = parser.parse_args()

app_url = "https://script.google.com/macros/s/AKfycbxLwJWFifMBoFxLQ3CpaTCPJCXq7AErtbsUxq13zqRxHZmS9ttqf0whZR83bkGZHx8/exec"


def send_command(command):
    form_data = {
        "command": command
    }
    try:
        headers = {'Content-Type': 'application/json'}

        response = requests.post(app_url, data=json.dumps(form_data), headers=headers)
        if response.status_code == 200:
            pass
            print("Form submitted successfully!")
            print(response.text)
        else:
            pass
            print(f"Failed to submit. Status code: {response.status_code}")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    send_command(args.command)