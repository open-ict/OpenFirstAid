# Wiring description

- Button:
  - One leg to GPIO14
  - Other leg to GND
  - GPIO14 uses INPUT_PULLUP

- LED:
  - Anode to GPIO2 through 220Ω resistor
  - Cathode to GND

- Buzzer:
  - Positive to GPIO27
  - Negative to GND

Optional DHT22:
- VCC to 3.3V
- GND to GND
- DATA to GPIO4
