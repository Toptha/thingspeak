import serial
import requests
import json

API_KEY = "J4UWURDGSEU1GDE2"
URL = "https://api.thingspeak.com/update"

ser = serial.Serial("COM3", 9600)

print("Listening to Arduino...")

while True:
    line = ser.readline().decode().strip()

    if line.startswith("{"):
        try:
            data = json.loads(line)

            payload = {
                "api_key": API_KEY,
                "field1": data["tmp"],
                "field2": data["light"],
                "field3": data["prox"],
                "field4": data["chk"]
            }

            r = requests.get(URL, params=payload)

            print("Sent:", payload)

        except:
            print("Invalid JSON:", line)