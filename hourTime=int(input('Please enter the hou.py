hourTime=int(input('Please enter the hour:"'))
dayOfTheWeek=str(input("Please enter the day of the week: "))
if dayOfTheWeek=='Monday' or dayOfTheWeek=='Tuesday' or dayOfTheWeek=='Wednesday' or dayOfTheWeek=='Thursday' or dayOfTheWeek=='Friday':
    if hourTime>=8 and hourTime <=21:
        print("Welcome, you shall pass")