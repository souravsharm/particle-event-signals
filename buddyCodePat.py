#ifndef SIGNAL_EVENT_NAME
#define SIGNAL_EVENT_NAME "buddy-signal"
#endif

int Led = D7;

void setup()
{ 
	pinMode(Led, OUTPUT);
}

void blink()
{
    digitalWrite(Led, HIGH);
    delay(250);
    digitalWrite(Led, LOW);
    delay(250);
    }
 void loop()
 {
    if(Particle.publish(SIGNAL_EVENT_NAME, "pat")==true)
    {
        int i = 0;
        while(i < 6 )
        {
            blink();
            i++;
        }
            delay(4000);
                
    
    }    
    
    
  }