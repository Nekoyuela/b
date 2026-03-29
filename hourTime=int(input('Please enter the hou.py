hourTime=int(input('Please enter the hour:"'))
dayOfTheWeek=str(input("Please enter the day of the week: "))
if dayOfTheWeek=='Monday' or dayOfTheWeek=='Tuesday' or dayOfTheWeek=='Wednesday' or dayOfTheWeek=='Thursday' or dayOfTheWeek=='Friday':
    if hourTime>=8 and hourTime <=21:
        print("Welcome, it's open. You shall pass.")
    elif hourTime <8 and hourTime >=1:
        print("Sorry, it's too early to enter. Please come back around 8am.")
    elif hourTime >21 and hourTime <=24:
        print("Sorry, it's too early to enter. Please come back tomorrow morning.")
    else:
        print("Invalid hour entered. Please enter a valid number between 1 and 24.")
elif dayOfTheWeek =='Saturday':
    if hourTime >=13 and hourTime <=20:
        print("Welcome, it's open. You shall pass.")
    elif hourTime <13 and hourTime >=1:
        print("Sorry, it's too early to enter. Please come back around 1pm.")
    elif hourTime >20 and hourTime <=24:
        print("Sorry, it's too early to enter. Please come back tomorrow afternoon.")
elif dayOfTheWeek =='Sunday':
    print("Sorry, it's closed on Sundays. Please come back tomorrow.")
else:
    print("Invalid day of the week entered. Please enter a valid day (e.g., Monday, Tuesday, etc.).")
    # Hola don pepito 