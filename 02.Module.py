# Module is tool that help the user to download a set of codes regarding any perticular topic
# Use pip to download any Module
# Ex. its like downloading any data and later use it for your usepip 

import pyjokes
joke = pyjokes.get_joke()
print(joke)

# COMMAND - this is like a leave note as u can see the hastag at the starting of few lines
# these wont be considered as a code during run but there as an instruction for the readers
# To use this tool click ctrl+/ after selecting the line or also u can use '''like this''' or """ like this"""

# pip install pyttsx3 -> gives voice over of what u type

import pyttsx3
engine = pyttsx3.init()
engine.say("Nigama, hi")
engine.runAndWait()