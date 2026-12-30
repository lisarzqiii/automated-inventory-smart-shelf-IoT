// Simulasi 1 titik smart shelf: SKU006 Kopi Sachet (Rak R06)
#include <WiFi.h>
#include <WiFiClientSecure.h>
#include <HTTPClient.h>
#include "HX711.h"

const char* URL = "ISI_URL_WEB_APP_APPS_SCRIPT";
const char* TOKEN = "ISI_TOKEN_PERANGKAT";   // jangan unggah token asli ke GitHub
const float TARA = 0.8, BERAT_UNIT = 0.25;   // kg
const int SAFETY = 30, ROP = 130;

HX711 scale;
int terakhir = -1;

void setup() {
  Serial.begin(115200);
  scale.begin(16, 4);          // DT, SCK
  scale.set_scale(420);        // Wokwi 50kg: 420 hitungan per kg
  WiFi.begin("Wokwi-GUEST", "", 6);
  while (WiFi.status() != WL_CONNECTED) delay(300);
  Serial.println("WiFi tersambung. Geser beban pada HX711.");
}

void loop() {
  float kg = scale.get_units(5);
  int jumlah = max(0, (int)round((kg - TARA) / BERAT_UNIT));
  if (jumlah != terakhir) {
    String status = jumlah <= SAFETY ? "Critical" : jumlah <= ROP ? "Reorder" : "Safe";
    Serial.printf("Berat %.2f kg | %d unit | %s\n", kg, jumlah, status.c_str());
    int ubah = terakhir < 0 ? 0 : jumlah - terakhir;
    String body = String("{\"token\":\"") + TOKEN + "\",\"sku\":\"SKU006\",\"berat\":" +
                  String(kg, 2) + ",\"jumlah\":" + jumlah + ",\"ubah\":" + ubah + "}";
    WiFiClientSecure client;
    client.setInsecure();      // hanya untuk simulasi
    HTTPClient http;
    http.begin(client, URL);
    http.addHeader("Content-Type", "application/json");
    Serial.printf("HTTP %d\n", http.POST(body));  // 302 = normal pada Apps Script
    http.end();
    terakhir = jumlah;
  }
  delay(3000);
}
