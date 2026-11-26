
import argparse

import serial
import csv
import time
from datetime import datetime
from pathlib import Path

import requests
import json

parser = argparse.ArgumentParser(description='Get data from Arduino')
parser.add_argument('--port', type=str, default='COM3', help='Serial port to use')
parser.add_argument('--baudrate', type=int, default=9600, help='Baud rate')
parser.add_argument('--output', type=str, default="data.log", help='Output file name')
args = parser.parse_args()

OUTPUT_FILE = Path() / args.output

app_url = "https://script.google.com/macros/s/AKfycbxG4xB8rYXq6UHpzCYwCgL0JGKAtTumAcW7BrPvDQ4CLV810WdNlldrvt9jx8VBJVI/exec"

# 3. Send the POST request to submit the form
def get_command():
    try:
        response = requests.get(app_url)
        if response.status_code == 200:
            pass
            print("Form submitted successfully!")
            print(response.text)
        else:
            pass
            print(f"Failed to submit. Status code: {response.status_code}")
    except Exception as e:
        print(f"An error occurred: {e}")
    command = json.loads(response.content)["value"]
    if command == "NONE":
        return None
    try:
        headers = {'Content-Type': 'application/json'}
        response = requests.post(app_url, data=json.dumps({"command": "NONE"}), headers=headers)
        if response.status_code == 200:
            pass
            print("Form submitted successfully!")
            #print(response.text)
        else:
            pass
            print(f"Failed to submit. Status code: {response.status_code}")
    except Exception as e:
        print(f"An error occurred: {e}")
    return command


def log(data):
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    data = f"{timestamp},{data}"
    with OUTPUT_FILE.open("a", newline="\n", encoding="utf-8") as f:
        f.write(f"{data}\n")
        print(f"{data}")


form_url = "https://docs.google.com/forms/d/e/1FAIpQLSeJTZJz0i330oJXzWOcL5ylCoET-GqAbhNkpQ2_cJCoz-1h2A/formResponse"
def send_to_cloud(data):
    form_data = {
        "entry.693341891": data
        #"dlut": "1795546485044",
        #"fvv": "1",
        #"fbzx": "8219195604761617326"
    }
    try:
        headers = {'Content-Type': 'application/x-www-form-urlencoded'}

        response = requests.post(form_url, data=form_data, headers=headers)
        if response.status_code == 200:
            pass
            print("Form submitted successfully!")
            #print(response.text)
        else:
            pass
            print(f"Failed to submit. Status code: {response.status_code}")
    except Exception as e:
        print(f"An error occurred: {e}")

def main():
    try:
        with serial.Serial(
            port=args.port,
            baudrate=args.baudrate,
            timeout=1
        ) as ser:
            time.sleep(2)  # Wait for the serial connection to initialize

            file_exists = OUTPUT_FILE.exists() and OUTPUT_FILE.stat().st_size > 0

            with OUTPUT_FILE.open("w", newline="\n", encoding="utf-8") as f:
                writer = csv.writer(f)
                # Write header if this is a new file
                if not file_exists:
                    writer.writerow(["Timestamp", "Arduino Data"])
                    f.flush()
                print(f"Logging data to: {OUTPUT_FILE}")
                
                while True:
                    # ser.send(b'a1') # a2;a3;s0;s1;<else>
                    command = get_command()
                    if command:
                        ser.write(command.encode('utf-8'))
                    data = ser.readline().decode('utf-8').strip()
                    if not data:
                        continue
                    log(data)
                    send_to_cloud(data)
    except KeyboardInterrupt:
        print("Exiting...")
    except serial.SerialException as error:
        log(f"Serial connection error: {error}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == '__main__':
    main()