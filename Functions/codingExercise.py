# To guess the days of month

year = int(input("enter the current year"))
def daysInMonth(monthNumber):
    if monthNumber == 1:
        print(31)
    elif monthNumber == 2:
        if (year % 100 != 0 and year % 4 == 0) or year % 400 == 0:
            print(29)
        else:
            print(28)
    elif monthNumber == 3:
         print(31)
    elif monthNumber == 4:
        print(30)
    elif monthNumber == 5:
        print(31)
    elif monthNumber == 6:
        print(30)
    elif monthNumber == 7:
        print(31)
    elif monthNumber == 8:
         print(31)
    elif monthNumber == 9:
        print(30)
    elif monthNumber == 10:
        print(31)
    elif monthNumber == 11:
        print(30)
    elif monthNumber == 12:
        print(31) 

daysInMonth(2)                           