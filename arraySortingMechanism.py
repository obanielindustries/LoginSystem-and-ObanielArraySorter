first_Array = [
    "Manchester United",
    "Chelsea",
    "Liverpool",
    "Arsenal",
    "Manchester City",
    "Tottenham",
    "Everton",
    "Leicester City",
    "West Ham United",
    "Aston Villa",
    "Newcastle United",
    "Wolverhampton Wanderers",
    "Crystal Palace",
    "Southampton",
    "Brighton & Hove Albion",
    "Obaniel Team",
]

# HEY DEV, THIS IS AN OBANIEL PROGRAM THAT FIRST BREAKS A LIST IN THIS FORMAT [] TO A LIST IN THIS FORMAT [[]] with each list child containing two children... I can decide to make this even more modular in comming versions.

# print(10 % 2) when I wanted to confirm something....


def createFixtures(targetArray, targetChildLength):

    if len(targetArray) % targetChildLength != 0:
        print("Unable to pair teams... Please check inputs and try again")
        return
    fixturesArr = [[]]
    # for simplicity sake, I just inputted the start array for fixturesArr. I could have done this instead >>
    # if (len(fixturesArr) <= 0): fixturesArr.append([])
    # but I know that at the beginning it will have a length of zero.

    currentIndex = 0  # initial index to start looping with. Once this value is read at this point, I think bro's work is done😁

    def inputEl(currentIndex):

        # next step --- checking to see if the lastArray in fixturesArr's length is less than 2, if it is, move on to the next step.
        if len(fixturesArr[len(fixturesArr) - 1]) >= targetChildLength:
            fixturesArr.append([])

            # changed this step multiple times  order... what not..
            # noticed that using if/else would make some of the steps to skip as the else block gets ignored anytime I use a new value.

        if len(fixturesArr[len(fixturesArr) - 1]) < targetChildLength:
            # print(currentIndex)
            # I had to PRINT THE CURRENT INDEX when I did not understand why my program was skipping some values in the list...
            fixturesArr[len(fixturesArr) - 1].append(targetArray[currentIndex])

    # I had to use my senses to figure out a way to ensure that InputEl function runs with this currentIndex as zero from the start while having the while😁 loop do some juicy increments...

    inputEl(currentIndex)
    while currentIndex < len(targetArray) - 1:
        currentIndex += 1

        # notice the order of this particular part. I increase the currentIndex, before calling the function with it. NOTE THAT CURRENT INDEX FROM THIS POINT IS 1, 2, 3, 4, 5, 6

        inputEl(currentIndex)

    # I  was able to get to this point by printin the currentIndex for each run, and checking what it was like.

    # inputEl(0)

    return fixturesArr


fixtures = createFixtures(first_Array, 2)


def printTeams(teamArr):
    print(
        " \n \n \n Welcome to the 2026 Match... We will be having the following matches..."
    )

    # startArr = []
    # for i in range(teamSplit):
    #     startArr.append(f"Team{i}")
    # print(startArr)

    # just trying to make part dynamic as well... appears it didn't work out.. Try again another time.

    for [teamX, teamY] in teamArr:
        print(f"\n -----------------{teamX} vs {teamY}----------------------")
    print("\n \n \n")


printTeams(fixtures)

# -- USER MANUAL FOR THIS PARTICULAR PROGRAM --
# THE  MAIN FUNCTION THAT TAKES CREATE FIXTURES, TAKES AN ARRAY, AND THE CHILD SPLIT VALUE (IE  THE NUMBER OF CHILDREN WE WANT EACH PARENT CHILD TO HAVE. )

# ----------------------------------------------------------------------------------------------

# THE PRINTTEAMS FUNCTION TAKES AN ALREADY FORMATTED ARRAY OF FIXTURES , RUNS AN ITERATION THAT LOOPS THROUGH ALL CHILDREN IN THE PARENT, AND GIVES US AN OUTPUT.
