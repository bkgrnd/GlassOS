import pickle
import time

def write():
    text = input(" admin/textedit > ")
    # bro wtf
    # am i dumb or is this weird as fuc
    # brodie youre saving everything as text.txt?!?!!??
    # youre overlapping the mf jfojdspfjdofjpdsjf the fuckingefbegnoir the FILES every time you WRITE
    # what is this
    # erghhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhh
    # btw why pickle
    # anyway bye
    #
    # gng i lowk ate a sandwich :rofl: :crossed_fingers:
    #
    # - penguin
    print(f"Saved file as text.txt")
    # ^^^ bro why the hell are you printing "saved file" when the file saving happens one statement downwards
    # wtf
    pickle.dump(text, open("text.txt","wb"))

def opentext():
    text = input(" admin/texteditor.gos > ")
    try:
        print(" opening file..")
        fromfile = pickle.load(open("text.txt", "rb"))
        print(fromfile)
    except FileNotFoundError:
        print("file doesnt exist")

def clock():
    t = time.localtime()
    current_time = time.strftime("%H:%M:%S", t)
    print("Current time is " + current_time)

def help():
    print("""All system commands:
    write : makes a new .txt file (dont edit the file outside the os or it will go boom boom and commit kernel wallshart)
    opentext : open text.txt
    clock : shows current time
    shutdown : closes this commandline
    cowsay [text] : makes cool cow say stuff""")

def shutdown():
    print("Shutting down...")
    quit()