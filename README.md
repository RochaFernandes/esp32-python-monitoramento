# ESP32 + Python – Monitoramento Serial

Este projeto utiliza um ESP32 e um programa em Python para realizar a comunicação via porta Serial, permitindo o envio, recebimento e visualização de dados simulados de sensores em tempo real.

## 🔧 Componentes e ferramentas utilizadas

* ESP32
* Cabo USB
* Computador
* Arduino IDE
* Python
* Biblioteca PySerial

## ⚙️ Funcionamento

* O ESP32 gera dados simulados de temperatura, umidade, distância e presença.
* Os dados são enviados para o computador por meio da comunicação Serial via USB.
* O Python recebe as informações enviadas pelo ESP32.
* Os dados são tratados, separados e exibidos no terminal de forma organizada.
* O sistema utiliza uma estrutura simples de leitura contínua, permitindo acompanhar os valores em tempo real.

Exemplo de dados enviados pelo ESP32:

```text
28.5,70,15,1
```

Cada valor representa:

```text
Temperatura: 28.5 °C
Umidade: 70%
Distância: 15 cm
Presença: 1
```

## 🧠 Aprendizados envolvidos

* Comunicação Serial entre ESP32 e Python
* Envio de dados do microcontrolador para o computador
* Leitura de informações usando a biblioteca PySerial
* Tratamento de strings em Python
* Separação de dados utilizando vírgulas
* Organização de código para projetos de portfólio
* Integração entre sistemas embarcados e software

## 📘 Bibliotecas utilizadas

No ESP32, foi utilizada a comunicação Serial nativa da IDE Arduino:

```cpp
Serial.begin(115200);
```

No Python, foi utilizada a biblioteca:

```text
pyserial
```

Instalação pelo terminal:

```bash
pip install pyserial
```

## 🖼️ Imagem do projeto

![ESP32 + Python - Monitoramento Serial](./Imagem.jpg)

---

## 💻 Exemplo de saída no terminal

```text
Recebendo dados do ESP32...
Temperatura | Umidade | Distância | Presença
28.5 °C | 70% | 15 cm | 1
29.1 °C | 65% | 30 cm | 0
27.8 °C | 72% | 20 cm | 1
```

---

## ▶️ Como executar

### 1. Enviar o código para o ESP32

Abra o arquivo `esp32_serial.ino` na Arduino IDE, selecione a placa ESP32 e envie o código para o microcontrolador.

### 2. Instalar a biblioteca no Python

No terminal, execute:

```bash
pip install pyserial
```

### 3. Configurar a porta Serial

No arquivo Python, altere a porta conforme a porta utilizada pelo ESP32 no seu computador:

```python
porta = "COM3"
```

Exemplos comuns:

```python
porta = "COM4"
porta = "COM5"
porta = "COM6"
```

A porta pode ser verificada na Arduino IDE em:

```text
Ferramentas > Porta
```

### 4. Executar o programa Python

Dentro da pasta do projeto, execute:

```bash
python receber_dados.py
```

---

## 👨‍💻 Autor

Projeto desenvolvido por Enrike Rocha Fernandes – estudante de Engenharia de Controle e Automação.
Foco em sistemas embarcados, automação prática, integração entre hardware e software e domínio dos conceitos através da prática manual.

---

📌 Este projeto foi desenvolvido com foco em **compreensão total da comunicação entre ESP32 e Python**, utilizando uma estrutura simples, organizada e adequada para estudos, testes e portfólio.

