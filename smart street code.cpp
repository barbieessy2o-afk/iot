int pir =7;
int light=A0;
int led=4;
int usiku;
int sacco;

void setup()
{
  pinMode(led, OUTPUT);
  pinMode(pir, INPUT);
  pinMode(light, INPUT);
  Serial.begin(9600);
  
}

void loop()
{
  usiku=analogRead(light);
  sacco=digitalRead(pir);
  
  if(usiku<=440 ){
    digitalWrite(led, HIGH);
  }else if(sacco == HIGH){
    digitalWrite(led, HIGH);
      
  }else{
  digitalWrite(led, LOW);
  }
  
  Serial.println(sacco);
}
  