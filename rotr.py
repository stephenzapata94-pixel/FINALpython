waterWindow = int(input("Please enter your water window: ")) # this will be used as a hard block that users will enter it will later let users know if they are over their water window and have to do more steps to get it in restrictions
multiRun = int(input("How many zones can you run at once? "))
rotors = int(input("Please enter total rotor zones on property: "))
rtime= int(input("How long do you want rotors to run? "))

# function2    
def rotr():
    return(float(rotors * rtime /60 / multiRun))
rotr()

def totalWaterTime():
    return(float( rotr()))
totalWaterTime()

while totalWaterTime() > waterWindow:
    print(f"Your total watering time",totalWaterTime(),"hrs is over the water window, ",waterWindow, "hrs." " You will have to adjust your watering times or apply for a watering variance if the water window is set by your local governemt.")
    rtime= int(input("How long do you want rotors to run? "))

if totalWaterTime() <= waterWindow > 0:
    print(f"You can water safely within the water window. Your total water time is: ", totalWaterTime(), "hrs.")