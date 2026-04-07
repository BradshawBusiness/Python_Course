import network
import ntptime
import time
from machine import Pin, PWM


#HARDWARE SETUP
#      Setup the Servo on Pin D9 (50Hz for SG90) and IR Receiver on Pin D11
servo = PWM(Pin("D9"), freq=50)
ir_sensor = Pin("D11", Pin.IN)

# This "flag" prevents the alarm from triggering multiple times in the same minute
alarm_has_triggered = False 
alarm_active = None

#CONNECT TO NETWORK
wlan = network.WLAN(network.STA_IF)
wlan.active(True)
wlan.connect("ATTZSHieKy", "Rockyunit488")              # Suitemates080124

print("Connecting to Wi-Fi...")
while not wlan.isconnected():
    time.sleep(0.5)
print("Connected!")

#SYNC HARDWARE CLOCK
try: 
    ntptime.settime()
    print("Time synced with NTP server.")
except:
    print("Error: Could not sync time. Running on internal timer.")

alarmHour = int(input(print("Enter Hour: ")))
alarmMinute = int(input(print("Enter Minute: ")))
print(f"Your alarm is set for {alarmHour:02d}:{alarmMinute:02d}")

def set_angle(angle):
    # Map 0-180 degrees to pulse widths
    # Typical SG90 range is ~1000 to ~9000 out of 65535
    # Formula: (angle / 180) * (max - min) + min
    duty = int((angle / 180) * (8000 - 2000) + 2000)
    servo.duty_u16(duty)

set_angle(15)

#MAIN ALARM LOOP
while True:
    # Get the raw UTC time
    utc_time = time.localtime()
    utc_hour, minute, second = utc_time[3], utc_time[4], utc_time[5]
    
    local_hour = (utc_hour - 4) % 24                      # Adjust for Eastern Daylight Time (UTC - 4)
    
    #GET IN MILITARY TIME & CLEAN IT UP 
    print(f"Current Military Time: {local_hour:02d}:{minute:02d}:{second:02d}", end="\r")

    #ALARM TRIGGER (currently set to 7:10 pm)
    # We check the hour and minute, and make sure it hasn't triggered yet this minute
    if local_hour == alarmHour and minute == alarmMinute and not alarm_has_triggered:
        alarm_has_triggered = True  # Set the flag so it doesn't loop back in
        
        print("\n" + "=" * 30)
        print("ALARM REACHED - DEPLOYING TARGET")
        print("=" * 30)

        #DEPLOY TARGET
        set_angle(90) 
        
        #UNTIL HIT LOOP
        alarm_active = True
        print("Waiting for IR hit...")
        
        while alarm_active:
            # ::: ADD SOUND LOGIC HERE :::
      
            
            #CHECK IF IR SENSOR IS HIT
            if ir_sensor.value() == 0:
                print("\nTARGET HIT! Alarm disabled.")
                
                #HIDE Target
                set_angle(-40) 
                time.sleep(1)


                #TURN OFF SOUND ::::::
              
                alarm_active = False 
            
            time.sleep(0.1)           #this is here to not fry the CPU
            
        print("Target hidden. Returning to clock mode...")

    # Once the minute passes, we reset the flag so it can trigger again tomorrow
    if alarm_active == False:
        alarm_has_triggered = True

    time.sleep(1)            #check clock every second