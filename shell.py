import kernel
import commands



# i wanna know why this following command does this
# why does it print the logo twice
# why
# why
# whydwishfsjidlf;gtr
# fuck
#what is life
#what am i s
#i tried so hard
# and got so far
# but in the end
# it doesnt even matter
#i tried so hard
# to lose ti all
# but intehened
# yo pls fix ts someone pls
# <3
kernel.init()
# ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
# ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
# ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
# ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
# ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
# ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
# ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
# ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
# ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
# ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
# ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^


while True:
    line = input(" admin > ").strip() # stripping whitespace shit >.<

    if line == "write":
        commands.write()

    if line == "opentext":
        commands.opentext()

    if line == "clock":
        commands.clock()

    if line == "shutdown":
        commands.shutdown()

    if line == "help":
        commands.help()

    # hi bkgrnd
    # you may be wondering why i am doing all the code for cowsay here and not in commands.py
    # well you see
    # it appears that i have no fucking idea how to implement cowsay with separate files
    # without doing circular imports and possibly fucking everything up
    # and so i say this with sincerity
    # i apologize for the action im about to do
    # 
    # feel free to delete this paragraph when (if) you accept my PR
    # - penguin
    #
    #
    # P.S. have you seen the repo for the pypi cowsay lib? Theres no way in HELL im implementing this into glassOS
    # sorry m8, im making my own cowsay
    # trust me it looks way better, just squint a little and maybe throw some bleach in your eyes and maybe set your device on fire
    if line.startswith("cowsay"):
        line = line[6:]
        print(f"""<<< {line} >>>
              ^^^^^^^^^^^^^^^^^^
              8_____8
              [ 1  1]
              ]   ---[              
              _______""") # what even is this.... im so sorry for this guys
        