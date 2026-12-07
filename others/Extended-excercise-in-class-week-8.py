days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

def leap_year(year):
    if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
        return True
    return False

def sum_years (year):
    sonam = 366
    for i in range (1, year):
        if leap_year(i):
            sonam += 366
        else:
            sonam += 365
    return sonam

def sum_pre_months (month, year):
    sothang = 0
    for i in range (0, month-1):
        if i == 1 and leap_year(year):
            sothang += 29
        else:
            sothang += days[i]
    return sothang

def count_days (day, month, year):
    songay = day + sum_years(year) + sum_pre_months (month,year)
    return songay

