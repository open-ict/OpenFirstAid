#include <WiFi.h>
#include <HTTPClient.h>

const char* ssid = "YOUR_WIFI";
const char* password = "YOUR_PASSWORD";
const char* apiUrl = "http://YOUR_SERVER_IP:8000/api/events";
const char* registerUrl = "http://YOUR_SERVER_IP:8000/api/devices/register";

const int buttonPin = 14;
const int ledPin = 2;
const int buzzerPin = 27;
String deviceId = "OFA-ESP32-001";

unsigned long lastPressTime = 0;
const unsigned long debounceDelay = 1000;

void beep() {
  tone(buzzerPin, 2000, 200);
}

void connectWiFi() {
  WiFi.begin(ssid, password);
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
  }
}

void registerDevice() {
  if (WiFi.status() == WL_CONNECTED) {
    HTTPClient http;
    http.begin(registerUrl);
    http.addHeader("Content-Type", "application/json");

    String payload = "{\"device_id\":\"" + deviceId + "\",\"location\":\"Demo Site\",\"description\":\"Emergency button node\"}";
    http.POST(payload);
    http.end();
  }
}

void sendEmergency() {
  if (WiFi.status() == WL_CONNECTED) {
    digitalWrite(ledPin, HIGH);
    beep();

    HTTPClient http;
    http.begin(apiUrl);
    http.addHeader("Content-Type", "application/json");

    String payload = "{\"device_id\":\"" + deviceId + "\",\"event_type\":\"panic_button\",\"status\":\"ALERT\",\"notes\":\"Emergency button pressed\"}";
    http.POST(payload);
    http.end();

    delay(1000);
    digitalWrite(ledPin, LOW);
  }
}

void setup() {
  Serial.begin(115200);
  pinMode(buttonPin, INPUT_PULLUP);
  pinMode(ledPin, OUTPUT);
  pinMode(buzzerPin, OUTPUT);
  digitalWrite(ledPin, LOW);

  connectWiFi();
  registerDevice();
}

void loop() {
  if (digitalRead(buttonPin) == LOW) {
    unsigned long now = millis();
    if (now - lastPressTime > debounceDelay) {
      sendEmergency();
      lastPressTime = now;
    }
  }
}
