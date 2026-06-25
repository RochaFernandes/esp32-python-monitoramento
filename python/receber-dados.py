import serial
import time

porta  = "COM5"
velociade = 115200

try:
    esp32 = serial.Serial(porta, velociade, timeout=1)
    time.sleep(2)

    print("Recebendo dados do ESP32...")
    print("Temperatura | Umidade | Distancia | Presença")

    while True:
        linha = esp32.readline().decode("utf-8").strip()

        if linha:
            dados = linha.split(",")

            if len(dados) == 4:
                temperatura = dados[0]
                umidade = dados[1]
                distancia = dados[2]
                presenca = dados[3]

                print(f"{temperatura}°C | {umidade}% | {distancia}cm | {presenca}")

except serial.SerialException:
    print("Erro: não foi possível conectar ao ESP32.")
    print("Verifique se a porta COM está certa.")

except KeyboardInterrupt:
    print("\nPrograma encerrado.")