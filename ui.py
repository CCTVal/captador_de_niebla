import tkinter as tk
from tkinter import ttk
import requests
import json

import argparse

parser = argparse.ArgumentParser(description='fog collector UI')
parser.add_argument('--deleteData', '-d', type=str, default='true', help='Whether data shall be deleted from the Google Sheet')
args = parser.parse_args()

root = tk.Tk()

app_url = "https://script.google.com/macros/s/AKfycbxLwJWFifMBoFxLQ3CpaTCPJCXq7AErtbsUxq13zqRxHZmS9ttqf0whZR83bkGZHx8/exec"

def send_command(command):
    print("send_command")
    form_data = {
        "command": command
    }
    try:
        headers = {'Content-Type': 'application/json'}
        command_entry.delete(0, tk.END)
        response = requests.post(app_url, data=json.dumps(form_data), headers=headers)
        if response.status_code == 200:
            pass
        else:
            print(f"Failed to submit. Status code: {response.status_code}")
    except Exception as e:
        print(f"An error occurred: {e}")

def update_label():
    print("Update_label")
    global humedad_value, temperatura_value, voltaje_value, corriente_ac_value, corriente_dc_value, estado_reles_value, estado_general_value
    global power_supply_status, power_supply_message
    try:
        form_data = {"deleteData": args.deleteData}
        response = requests.post(app_url, data=json.dumps(form_data), headers={'Content-Type': 'application/json'})
        if response.status_code == 200:
            data = response.json()
            data["values"].sort()
            values = data["values"][-1][-1]
            power_supply_status.config(text=data["ps_status"])
            power_supply_message.config(text=data["ps_message"])
        else:
            print(f"Failed to submit. Status code: {response.status_code}")
    except Exception as e:
        print(f"An error occurred: {e}")
    
    try:
        assert values[0] == "<" and values[-1] == ">", "invalid data format"
        
        values = values[1:-1].split(",")
        
        humedad_value.config(text=values[0])
        temperatura_value.config(text=values[1])
        voltaje_value.config(text=values[2])
        corriente_ac_value.config(text=values[3])
        corriente_dc_value.config(text=values[4])
        estado_reles_value.config(text=values[5])
        estado_general_value.config(text=values[6])
    except Exception as e:
        print("error", e)

    root.after(1500, update_label)


def start_updates():
    global update_label_button
    update_label_button.config(state=tk.DISABLED)
    root.after(10, update_label)

def create_ui():
    root.title("Captador de Niebla")

    frame = ttk.Frame(root, padding="10")
    frame.grid(row=3, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

    command_label = ttk.Label(frame, text="Comando:")
    command_label.grid(row=3, column=0, sticky=tk.W)

    global command_entry
    command_entry = ttk.Entry(frame)
    command_entry.grid(row=3, column=1, sticky=(tk.W, tk.E))

    send_button = ttk.Button(frame, text="Enviar", command=lambda: send_command(command_entry.get()))
    send_button.grid(row=3, column=2, sticky=tk.E)

    # Humedad, temperatura, voltaje, corriente AC, corriente DC, estado de los relés, estado general
    humedad_label = ttk.Label(frame, text="Humedad")
    humedad_label.grid(row=0, column=0)

    temperatura_label = ttk.Label(frame, text="Temperatura")
    temperatura_label.grid(row=0, column=1)

    voltaje_label = ttk.Label(frame, text="Voltaje")
    voltaje_label.grid(row=0, column=2)

    corriente_ac_label = ttk.Label(frame, text="Corriente AC")
    corriente_ac_label.grid(row=0, column=3)

    corriente_dc_label = ttk.Label(frame, text="Corriente DC")
    corriente_dc_label.grid(row=0, column=4)

    estado_reles_label = ttk.Label(frame, text="Estado de los Relés")
    estado_reles_label.grid(row=0, column=5)

    estado_general_label = ttk.Label(frame, text="Estado General")
    estado_general_label.grid(row=0, column=6)

    global humedad_value, temperatura_value, voltaje_value, corriente_ac_value, corriente_dc_value, estado_reles_value, estado_general_value
    humedad_value = ttk.Label(frame, text="?")
    humedad_value.grid(row=1, column=0)

    temperatura_value = ttk.Label(frame, text="?")
    temperatura_value.grid(row=1, column=1)

    voltaje_value = ttk.Label(frame, text="?")
    voltaje_value.grid(row=1, column=2)

    corriente_ac_value = ttk.Label(frame, text="?")
    corriente_ac_value.grid(row=1, column=3)

    corriente_dc_value = ttk.Label(frame, text="?")
    corriente_dc_value.grid(row=1, column=4)

    estado_reles_value = ttk.Label(frame, text="?")
    estado_reles_value.grid(row=1, column=5)

    estado_general_value = ttk.Label(frame, text="?")
    estado_general_value.grid(row=1, column=6)

    global update_label_button
    update_label_button = tk.Button(
        root, text="Start Updates", command=start_updates)
    update_label_button.grid(row=2, column=0, pady=10)


    power_supply_label = ttk.Label(frame, text="Fuente de voltaje:")
    power_supply_label.grid(row=4, column=0, sticky=tk.W)

    global power_supply_entry, power_supply_status, power_supply_message
    power_supply_entry = ttk.Entry(frame)
    power_supply_entry.grid(row=4, column=1, sticky=(tk.W, tk.E))

    send_power_supply_button = ttk.Button(frame, text="Enviar", command=lambda: send_command("PS:" + power_supply_entry.get()))
    send_power_supply_button.grid(row=4, column=2, sticky=tk.E)

    power_supply_status_label = ttk.Label(frame, text="Estado de la fuente de voltaje:")
    power_supply_status_label.grid(row=5, column=0, columnspan=7, sticky=(tk.W, tk.E))

    power_supply_status = ttk.Label(frame, text="-")
    power_supply_status.grid(row=6, column=0, columnspan=7, sticky=(tk.W, tk.E))

    power_supply_message = ttk.Label(frame, text="-")
    power_supply_message.grid(row=7, column=0, columnspan=7, sticky=(tk.W, tk.E))

    root.mainloop()

if __name__ == "__main__":
    create_ui()
