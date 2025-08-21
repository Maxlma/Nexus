#define relay 2
String command;


void setup() {
  pinMode(relay, OUTPUT);
    Serial.begin(9600);
      Serial.print( "entre com a opcao");
    
}
 
void loop() {
    if(Serial.available()){
        command = Serial.readStringUntil('\n');
        //command = command.substring(0,command.length()-1);
         
        if(command.equals("UART")){
           digitalWrite(relay, HIGH);
           Serial.print("Comando Aceito");
              delay(1000);
        }
//        else if(command.equals("send")){
//            send_message();
//        }
  
    }
}
