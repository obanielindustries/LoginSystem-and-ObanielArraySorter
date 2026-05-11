# simple loginsystem freely offered unto you by OBANIEL INDUSTRIES...
users = []


def updateUsers(name, password):
    users.append({"name": name, "password": password})
    # as you can see, I tried to do this several times but It did not quite work.


# updateUsers("James", "Tiger")
# updateUsers("Titus", "tiniot")
# updateUsers("London Wow", "e9302")
# print(users)


# successfully done my simple analyseDetails function.
def analyseDetails(name, password):

    for user in users:
        if user["name"] == name and user["password"] == password:
            print("Matched")
            print(f"Welcome user {name}")
            return
    print("User details not found...")


# PROGRAMMING A COMPUTER TO PROGRAM A PROGRAM THAT PROGRAMS OTHER PROGRAMS THAT WERE PROGRAMMED.
# --obanielQuotes...

while True:
    print("Enter a command--- \n [1.] Login \n [2.] Register \n [3.] Exit")
    command = input("Choose Here...")
    if command == "2":
        # Register function running
        name = input("Enter your name here...: ")
        password = input("Enter your password...: ")
        updateUsers(name, password)
        print(
            f"Congratulations {name}. Your information has been sent to our database..."
        )

    elif command == "1":
        # check user details
        name = input("Enter your name...: ")
        password = input("Enter your password: ")
        analyseDetails(name, password)

    elif command == "3":
        print("We hate to see you leave but we have to let you go... LEAVE HERE NOW...")
        break
    else:
        print("Invalid command. Please try again")

# I believe this particular code is self explanatory.
