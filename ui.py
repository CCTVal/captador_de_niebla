import tkinter as tk
from tkinter import ttk
import requests
import json
from send_command import send_command, app_url

import argparse

parser = argparse.ArgumentParser(description='fog collector UI')
parser.add_argument('--deleteData', '-d', type=str, default='true', help='Whether data shall be deleted from the Google Sheet')
args = parser.parse_args()

root = tk.Tk()

def update_label():
    try:
        form_data = {"deleteData": args.deleteData}
        response = requests.post(app_url, data=json.dumps(form_data), headers={'Content-Type': 'application/json'})
        if response.status_code == 200:
            print("Got the data")
            print(response.text)
        else:
            print(f"Failed to submit. Status code: {response.status_code}")
    except Exception as e:
        print(f"An error occurred: {e}")
    print("response: ", response)
    data = response.json()
    data["values"].sort()
    values = data["values"][-1][-1]
    if values[0] != "<" or values[-1] != ">":
        print("Invalid data format")
        root.after(1000, update_label)
        return
    values = values[1:-1].split(",")
    global humedad_value, temperatura_value, voltaje_value, corriente_ac_value, corriente_dc_value, estado_reles_value, estado_general_value
    humedad_value.config(text=values[0])
    temperatura_value.config(text=values[1])
    voltaje_value.config(text=values[2])
    corriente_ac_value.config(text=values[3])
    corriente_dc_value.config(text=values[4])
    estado_reles_value.config(text=values[5])
    estado_general_value.config(text=values[6])
    root.after(1000, update_label)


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
    humedad_value = ttk.Label(frame, text="0%")
    humedad_value.grid(row=1, column=0)

    temperatura_value = ttk.Label(frame, text="0%")
    temperatura_value.grid(row=1, column=1)

    voltaje_value = ttk.Label(frame, text="0V")
    voltaje_value.grid(row=1, column=2)

    corriente_ac_value = ttk.Label(frame, text="0A")
    corriente_ac_value.grid(row=1, column=3)

    corriente_dc_value = ttk.Label(frame, text="0A")
    corriente_dc_value.grid(row=1, column=4)

    estado_reles_value = ttk.Label(frame, text="Off")
    estado_reles_value.grid(row=1, column=5)

    estado_general_value = ttk.Label(frame, text="OK")
    estado_general_value.grid(row=1, column=6)

    global update_label_button
    update_label_button = tk.Button(
        root, text="Start Updates", command=start_updates)
    update_label_button.grid(row=2, column=0, pady=10)
    root.mainloop()


if __name__ == "__main__":
    create_ui()
