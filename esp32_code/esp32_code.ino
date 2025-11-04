//#include <Streaming.h>

#define end_l_pin 0
#define end_r_pin 1
#define mot_spd 4
#define mot_dir_1_pin 3
#define mot_dir_2_pin 2
#define triger 10

uint64_t zn = 0;

volatile bool state_con_L = 1;
volatile bool state_con_R = 1;

void IRAM_ATTR con() {
  state_con_L = digitalRead(end_l_pin);
  state_con_R = digitalRead(end_r_pin);
}

void setup() {
  pinMode(mot_spd, OUTPUT);
  pinMode(mot_dir_1_pin, OUTPUT);
  pinMode(mot_dir_2_pin, OUTPUT);
  pinMode(triger, OUTPUT);

  pinMode(end_l_pin, INPUT_PULLUP);
  pinMode(end_r_pin, INPUT_PULLUP);

  Serial.begin(9600);
  attachInterrupt(end_l_pin, con, CHANGE);
  attachInterrupt(end_r_pin, con, CHANGE);
}
byte ms[8] = {0, 0, 0, 0, 0, 0, 0, 0};
int i = 0;
void loop() {
  while (Serial.available()) {
    char n = Serial.read();
    i++;
    if (n == ';') {
      zn = 0;
      for (int j = 0; j < i; j++) {
        zn += power(10, i - j) * ms[j] / 100;
        ms[j] = 0;
      }
      i = 0;
    }
    else
      ms[i] = conv_ch(n);
  }
  Serial.println(zn);
  if (zn / 1000 == 0) {
    go(zn * state_con_R);
  }
  else if (zn / 1000 == 1) {
    go((-(zn - 1000)) * state_con_L);
  }
  else if (zn / 1000 == 2) {
    pn();
    zn = 0;
  }
}
uint64_t power(int n, int st) {
  int nn = n;
  for (int i = 0; i < st; i++) {
    n *= nn;
  }
  return n;
}
int conv_ch(char n) {
  int zn = 0;
  for (int i = 0; i <= 9; i++) {
    if (i + 48 == n)
      zn = i;
  }
  return zn;
}
void go(int spd) {
  digitalWrite(mot_dir_1_pin, (spd < 0));
  digitalWrite(mot_dir_2_pin, (spd >= 0));
  analogWrite(mot_spd, constrain(abs(spd), 0, 255));
}
void pn() {
  digitalWrite(triger, 1);
  delay(250);
  digitalWrite(triger, 0);
  delay(100);
}
