import cmd
import os
import time
import getpass
import platform
import sys
import urllib.request
from datetime import datetime
import random


tag = "METE"
psw = "1234"


access_granted = False


logo = """
__  __ _______   _______ _______ ________ __  __ _____ 
|  \/  |__   __| / ____\ \ / / ____|__   __|  \/  / ____|                                        |¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯|
| \  / |  | |   | (___  \ V / (___    | |  | \  / | (___                                         |                        |       
| |\/| |  | |    \___ \  > <  \___ \  | |  | |\/| |\___ \                                        |                        |
| |  | |  | |    ____) | | | ____) |  | |  | |  | |____) |                                       |                        |
|_|  |_|  |_|   |_____/  | | _____/   |_|  |_|  |_|_____/                                        |                        |
                                                                                                 |________________________|

              [MT SYSTEMS]
              Version: Mark 2
              Status: Active
    
 
"""






def opening():
   
    global taginput
    taginput = input("Whats the USERNAME?=> ")
    pswinput = input("Whats the PASSWORD?=>")
    if (taginput, pswinput) == (tag, psw):
        global access_granted
        access_granted = True
        print(logo, end="", flush=True)
        


        type_print("PASSWORD AND USERNAME IS CORRECT", speed=0.00000001)
        print("\n BOOTING")
        for i in range (15):
            print(".", end="", flush=True)
            time.sleep(0.005)
        
        
        time.sleep(0.005)
        
        type_print("\n Welcome Sir, What can I help you with? ", speed=0.00000001)
        shell()

    else:
        print("Tag or Password is wrong")

        TORF = input("Do you want to continue(T/F):   ")
        if TORF.upper() == "T":
            opening()
        else:
            time_to_sleep()    




def shell():
    while True:
        
        cmd = input("mt@systems.2.0 > ").strip().lower()

        if cmd == "help":
            help()
        elif cmd == "clear":
            clear()
        elif cmd in ("time to sleep", "shutdown", "close", "shut", "end"):
            time_to_sleep()
        elif cmd in ("weather", "hava", "hava durumu", "hava nasıl?"):
            get_weather()
        elif cmd in ("clock", "time", "what time is it"):
            live_clock()
        elif cmd in ("coin flip", "coin", "yazı tura", "para at", "yazı tura at"):
            coin_flip()
        elif cmd in ("zar at", "roll a dice", "dice", "zar"):
            dice_roll()
        elif cmd == ("whoami"):
            whoami()
            
        
    

            
      
    
def clear():
    os.system('cls' if os.name == 'nt' else 'clear')


def type_print(text, speed=0.002):
  
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(speed)
    print()  



def get_weather():
    
    try:
        url = "https://wttr.in/Denizli?format=%l:+%C+%t+%h+%w"
        req = urllib.request.Request(url, headers={'User-Agent': 'curl/7.64.1'})
        with urllib.request.urlopen(req, timeout=3) as response:
            hava_durumu = response.read().decode('utf-8').strip()
            print(hava_durumu)
    except Exception as e:
        return f"Hava durumu alınamadı (Bağlantı Yok): {e}"

def time_to_sleep():
    print("Shutting down system")
    for i in range (15):
            print(".", end="", flush=True)
            time.sleep(0.005)
    time.sleep(1)
    print("\nGoodbye")
    time.sleep(1)
    
    sys.exit()

def help(): 
         print("\nCommands:")
         print(" help                                             - show this help")
         print(" clear                                            - clear screen")
         print(" time to sleep                                    - shutdown system")
         print(" whoami                                           - show current user")
         print(" weather                                          - show current weather")
         print(" time/clock                                       - live time")
         print(" zar at/roll a dice/dice/zar                      - dice roll")
         print("coin flip/coin/yazı tura/para at/yazı tura at     - coin flip")

def live_clock():
    print("Press CTRL+C to leave.\n")
    try:
        while True:
            timenow = datetime.now().strftime("%H:%M:%S")
            sys.stdout.write(f"\rSaat: {timenow}")
            sys.stdout.flush()
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nClock stopped.")

def coin_flip():
    sonuc = random.choice(["Yazı", "Tura"])
    print(f"{sonuc}")

def dice_roll():
    sonuc = random.randint(1, 6)
    print(f"{sonuc}")

def whoami():
    if access_granted:
        print("The name of the logged account is " + taginput)
    else:
        shell()


opening()
    