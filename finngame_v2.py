import sys
def pass_out():
    choice = input("Get up? (Y/N): ").lower()
    if choice == "y":
        choice = input("Get up? (Y/N): ").lower()
        if choice == "y":
            choice = input("Get up? (Y/N): ").lower()
            if choice == "y":
                print("In your determination, you manage to get up.")
                print("You make your way to your mother. You are well-loved.")
                print("Game not won nor lost.")
                sys.exit()
            elif choice == "n":
                print("You give up. You stay down.")
                print("Your mother cries when she finds you.")
                print("Game over.")
                sys.exit()
            else:
                print("Passivity is a fault. You stay down.")
                print("You mother, tears in her eyes, kisses your kitty head when she finds you.")
                print("Game over.")
                sys.exit()
        elif choice == "n":
            print("You give up. You stay down.")
            print("Your mother cries when she finds you.")
            print("Game over.")
            sys.exit()
        else:
            print("Passivity is a fault. You stay down.")
            print("Your mother, tears in her eyes, kisses your kitty head when she finds you.")
            print("Game over.")
            sys.exit()
    elif choice == "n":
        print("You're not even going to try?")
        print("You stay down.")
        print("Your mother cries when she finds you.")
        print("Game over.")
        sys.exit()
    else:
        print("Passivity is a fault. You stay down.")
        print("Your mother, tears in her eyes, kisses your kitty head when she finds you.")
        print("Game over.")
        sys.exit()

def mouse_chase():
    print("You spot a mouse.")
    choice = input("Chase it? (Y/N): ").lower()
    if choice == "y":
        choice = input("Keep chasing? (Y/N): ").lower()
        if choice == "y":
            choice = input("Keep chasing? (Y/N): ").lower()
            if choice == "y":
                print("You catch the mouse!")
                if is_full:
                    print("You are not hungry.")
                    choice = input("Do you eat the mouse anyway? (Y/N): ").lower()
                    if choice == "y":
                        print("Gluttonous feline!")
                        print("There is no saving you from your own greed. Too fat to go home, you remain where you are.")
                        print("Game over, stupid fat cat!")
                        sys.exit()
                    elif choice == "n":
                        print("You decide to take the mouse home as a present for your mother, returning home with a full stomach and a full mouth.")
                        print("You gleam with kitty pride when you present your gift. There is nothing suspicious about your mother walking to the trash can.")
                        print("Game won!")
                        sys.exit()
                    else:
                        print("You choose not to eat the mouse.")
                        print("To show its gratitude for your mercy, it offers up a slip of trash. You can't read, but it looks like there are numbers on it.")
                        choice = input("Take it? (Y/N): ").lower()
                        if choice == "y":
                            print("You accept the gift. It will make a good present for your mother.")
                            print("You return home and offer it to her.")
                            print("After reading the numbers, she checks something on her phone.")
                            print("She cheers and says something about a winning ticket. Whatever that means, your small kitty mind doesn't know.")
                            print("After that, you have a lot more food and a lot more toys.")
                            print("Game ascended! Good kitten.")
                            sys.exit()
                        else:
                            print("You refuse the gift.")
                            print("Nothing else on this side of the road, you decide to return home.")
                            print("A few days later, you find the TV remote on the floor.")
                            choice = input("Turn on the TV? (Y/N): ").lower()
                            if choice == "y":
                                print("You turn on the TV.")
                                print("A mouse you recognize is on air, getting interviewed. Wow, he's quite eloquent. You didn't know he could speak English.")
                                print("The mouse accepts a large check. First mouse billionaire? You have no clue what that means.")
                                print("Game won (By proxy?)")
                                sys.exit()
                            else:
                                print("You don't turn on the TV. Ah well, you probably weren't missing anything, anyway.")
                                print("That is enough adventure for you. You remain safe, full, and warm for the rest of your life.")
                                print("Game... won?")
                                sys.exit()
                else:
                    print("You feast. You are full after only half of the mouse.")
                    choice = input("Take the rest home as a gift for your mother? (Y/N): ").lower()
                    if choice == "y":
                        print("You decide to take the mouse home as a present for your mother, returning home with a full stomach and a full mouth.")
                        print("You gleam with kitty pride when you present your gift. There is nothing suspicious about your mother walking to the trash can.")
                        print("Game won!")
                        sys.exit()
                    else:
                        print("Wasteful, but alright. You leave the remainder of the mouse and return home.")
                        print("You live the rest of your life in comfort, no longer seeking adventure. You are loved, full, and warm.")
                        print("Game... won?")
                        sys.exit()
            else:
                print("You stop chasing the mouse. It gets away.")
                if is_full:
                    print("There is nothing interesting on this side of the road.")
                    choice = input("Return home? (Y/N): ").lower()
                    if choice == "y":
                        print("You return home.")
                        print("Your appetite for adventure, satiated, you remain there, full and safe.")
                        print("Game... won?")
                        sys.exit()
                    else:
                        print("You do not return home.")
                        print("You remain until your hunger grows and eventually overtakes you.")
                        pass_out()
                else:
                    print("The chase has further exhausted you.")
                    print("You pass out from hunger.")
                    pass_out()
        else:
            print("You stop chasing the mouse. It gets away.")
            if is_full:
                print("There is nothing interesting on this side of the road.")
                choice = input("Return home? (Y/N): ").lower()
                if choice == "y":
                    print("You return home.")
                    print("Your appetite for adventure, satiated, you remain there, full and safe.")
                    print("Game... won?")
                    sys.exit()
                else:
                    print("You do not return home.")
                    print("You remain until your hunger grows and eventually overtakes you.")
                    pass_out()
            else:
                print("The chase has further exhausted you.")
                print("You pass out from hunger.")
                pass_out()

    else:
        print("You do not chase the mouse. It scurries away.")
        if is_full:
            print("There is nothing interesting on this side of the road.")
            choice = input("Return home? (Y/N): ").lower()
            if choice == "y":
                print("You return home.")
                print("Your appetite for adventure satiated, you remain there, full and safe.")
                print("Game... won?")
                sys.exit()
            else:
                print("You do not return home.")
                print("You remain until your hunger grows and eventually overtakes you.")
                pass_out()
        else:
            print("You pass out from hunger.")
            pass_out()


print("You are a small cat.")
is_full = False
print("You are offered kibble.")
choice = input("Do you partake? (Y/N): ").lower()
if choice == "y":
    is_full = True
    print("Your stomach no longer growls.")
elif choice == "n":
    is_full = False
    print("Your stomach growls.")
else:
    print("You took too long to decide.")
    print("Your food goes stale and, stomach empty, so do you.")
    pass_out()
print("The front door has been left open.")
choice = input("Would you like to exit? (Y/N): ").lower()
if choice == "y":
    print("You have left the safety of your home.")
    print("The yard is empty. There is a road to your left.")
    choice = input("Cross the road? (Y/N): ").lower()
    if choice == "y":
        print("Carefully, you cross the road.")
        if is_full:
            mouse_chase()
        else:
            print("Having not eaten your kibble, your hunger catches up to you.")
            mouse_chase()
    else:
        print("You stay in your yard.")
        print("There is not much to do here.")
        if is_full:
            print("You wait until your mother comes to find you.")
            print("Your thirst for adventure quenched, you remain at home, comfortable and full.")
            print("Game... won?")
            sys.exit()
        else:
            print("You begin to hunger.")
            choice = input("Return home? (Y/N): ").lower()
            if choice == "y":
                print("The door is still open when you return, and your kibble is still out.")
                print("Your thirst for adventure quenched, you remain at home, comfortable and full.")
                print("Game... won?")
                sys.exit()
            elif choice == "n":
                print("Your hunger overtakes you.")
                pass_out()
            else:
                print("You wait in the yard.")
                print("The door is shut by the time you decide to go home.")
                print("You go hungry and freeze overnight. Your mother cries when she finds you.")
                print("Game over.")
                sys.exit()

elif choice == "n":
    print("You stay where you are familiar.")
    if is_full:
        print("Nothing changes. Your small kitty mind cannot feel as though it is missing out. You live in comfort, full and warm.")
        print("Game... won?")
        sys.exit()
    else:
        print("Nothing changes. You live in comfort until your hunger overtakes you.")
        pass_out()
else:
    print("The wind swings the door shut.")
    if is_full:
        print("Nothing changes. Your small kitty mind cannot feel as though it is missing out. You live in comfort, full and warm.")
        print("Game... won?")
        sys.exit()
    else:
        print("Nothing changes. You live in the closest thing to comfort until your hunger overtakes you.")
        pass_out()