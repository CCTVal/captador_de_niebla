import argparse
import requests
import json

parser = argparse.ArgumentParser(description='Send commands to the fog collector')
parser.add_argument('--command', '-c', type=str, default='a0', help='Command to send')
args = parser.parse_args()



app_url = "https://script.google.com/macros/s/AKfycbwf_blUG7O2HibXesAXbvZQFV_8ROBzlkKt1guNlafKQM3Ek5Ea8prQjpnqgqFm7Y4/exec"

form_data = {
    "command": args.command
}

# 3. Send the POST request to submit the form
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
