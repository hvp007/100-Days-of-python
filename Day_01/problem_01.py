# ============================================================
# Day 1 of 100 Days of Python
# Problem: Leap Year Checker                    Difficulty: Easy
# ============================================================
#
# Problem Statement:
#   A leap year has 366 days instead of 365. Given a year, decide
#   whether it is a leap year.
#
#   In the Gregorian calendar, a year is a leap year if:
#     - it is divisible by 4,
#     - EXCEPT if it is also divisible by 100, then it is NOT a leap year,
#     - UNLESS it is also divisible by 400, then it IS a leap year.
#
#   So 2000 and 2024 are leap years, but 1900 and 2023 are not.
#
# Input Format:
#   A single line containing an integer, year.
#
# Output Format:
#   Print True if the year is a leap year, otherwise print False.
#
# Constraints:
#   1900 <= year <= 100000
#
# Sample Input 0:
#   1990
#
# Sample Output 0:
#   False
#
# Explanation 0:
#   1990 is not divisible by 4, so it is not a leap year.
#
# Sample Input 1:
#   2000
#
# Sample Output 1:
#   True
#
# Explanation 1:
#   2000 is divisible by 4 and by 100, but it is also divisible
#   by 400, so it is a leap year.
#
# Sample Input 2:
#   1900
#
# Sample Output 2:
#   False
#
# Explanation 2:
#   1900 is divisible by 4 and by 100, but not by 400,
#   so it is not a leap year.
#
# Hint:
#   The % (modulo) operator gives the remainder of a division.
#   If year % 4 == 0, the year is divisible by 4.
#
# ============================================================
# Write your solution below this line
# ============================================================



years = [
    1900, 1904, 1990, 1996, 2000,
    2001, 2004, 2008, 2012, 2016,
    2020, 2023, 2024, 2025, 2028,
    2100, 2200, 2300, 2400, 2500
]


for year in years:
    if year % 400 == 0:
        print(True)
    elif year % 100 == 0:
        print(False)
    elif year % 4 == 0:
        print(True)
    else:
        print(False)
