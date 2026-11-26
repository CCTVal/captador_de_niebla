//Sensor read and control fog firmware to sensor Board
//Read serial by raspberry pi 4 for fog capture CCTVal system
#include <Wire.h>
#include <SPI.h>
#include <Adafruit_Sensor.h>
#include <Adafruit_BME280.h>
#define time 1000
#define fog_1 2
#define fog_2 3
#define fog_3 4
#define fog_4 5
#define Isensor A0
#define ACS_DC A1
#define ACS_AC A2
//#define BME_SCK 13
//#define BME_MISO 12
//#define BME_MOSI 11
//#define BME_CS 10
#define SEALEVELPRESSURE_HPA (1013.25)

Adafruit_BME280 bme;

int h = 100;
float t = 0.0;
float p = 0.0;
int v = 15000;
float i = 0.001;
float i_ac = 0.001;
float i_dc = 0.001;
String status = "OK";
uint8_t control = 0b110;

const float VREF = 5.0;
const float SENS = 0.185;   // ACS712 5A: 185 mV/A
const float VZERO = 2.5;

byte c0 = B11111111;
byte c1 = B11111011;
byte c2 = B11110011;
byte c3 = B11100011;
byte s0 = B00100000;
byte s1 = B11011111;

void setup() {
  // init serial read
  Serial.begin(9600);
  if (! bme.begin(0x76, &Wire)) {
    status = "ERROR";
  }
  status = "OK";
  DDRD = B11111111;
  PORTD = c0;
}

void loop() {
  if (Serial.available() > 0) {
    String command = Serial.readStringUntil('\n');
    command.trim();
    if (command == "a1") {
      PORTD = c1;
    }
    else if (command == "a2") {
      PORTD = c2;
    }
    else if (command == "a3") {
      PORTD = c3;
    }
    else if (command == "s0") {
      PORTD |= s0;
    }
    else if (command == "s1") {
      PORTD &= s1;
    }
    else {
      PORTD = c0;
    }
  }
  i_ac = readCurrentAC();
  i_dc = readCurrentDC();
  i = analogRead(Isensor)*(5.0/1023.0);
  t = readTemp();
  h = readHumm();
  delay(time);
  data_send();
}

//functions
void data_send() {
  // Humedad, temperatura, voltaje, corriente AC, corriente DC, estado de los relés, estado general
    Serial.println(String("<") + h + "," + String(t, 3) + "," + v + "," + String(i_ac, 3) +","  + String(i_dc, 3) + "," + String(PORTD)+","+String(status) + ">");
    delay(1000);
}

float readCurrentDC() {
  int adc = analogRead(ACS_DC);
  float voltage = adc * VREF / 1023.0;
  return (voltage - VZERO) / SENS;
}

float readCurrentAC() {
  const int samples = 200;
  float sumSq = 0;
  for (int n = 0; n < samples; n++) {
    int adc = analogRead(ACS_AC);
    float voltage = adc * VREF / 1023.0;
    float current = (voltage - VZERO) / SENS;
    sumSq += current * current;
  }
  return sqrt(sumSq / samples);
}

float readTemp(){
  float temp = bme.readTemperature();
  return temp;
}

float readPress(){
  float press = bme.readPressure() / 100.0F;
  return press;
}

float readHumm(){
  float humm = bme.readHumidity();
  return humm;
}

float readAlt(){
  float alt = bme.readAltitude(SEALEVELPRESSURE_HPA);
  return alt;
}