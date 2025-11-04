int led = 3;
int pir=2;
int mwizi;
void setup()
{
  pinMode(led, OUTPUT);
  pinMode(pir, INPUT);
  Serial.begin(9600);
}

void loop()
{
  mwizi=digitalRead(pir);
  
  if(mwizi ==HIGH){
  digitalWrite(led, HIGH);
  }else{
  digitalWrite(led, LOW);
  }
  

}