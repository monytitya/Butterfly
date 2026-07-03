
#while loop with if
answer = input("Are we there yet?")

while answer != "yes":
    answer = input("One more hours?")
    answer = input("Are we there yet?")
    answer = input("Almost there!")
    answer = input("Are we there yet?")
    answer = input("Don't make me pull over!")
    answer = input("Are we there yet?")
    if answer == "yes":
        print("Let's go!")
