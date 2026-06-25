void setup() {
  Serial.begin(115200);

}

void loop() {
  float temperatura =  random(250, 350) / 10;
  int umidade  = random(50, 90);
  int distancia = random(5, 100);
  int presenca = random(0, 2);

  Serial.print(temperatura);
  Serial.print(",");
  Serial.print(umidade);
  Serial.print(",");
  Serial.print(distancia);
  Serial.print(",");
  Serial.println(presenca);

  delay(1000);
  

}
