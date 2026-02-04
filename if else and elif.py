# age = int(input("Enter your age: "))
# if age > 18:
#     print("you can siginin ")
# else:
#     print("you can not siginin ")
'''
o/p
Enter your age: 12
you can not siginin
'''
from win32con import LBSELCHSTRING

#  SIMPLE NUMBER GAME
#
# print("   SIMPLE NUMBER GAME   ")
#
# print("  In this game their are some instructions ")
# print("  you need to enter a number between 1 to 100  ")
#
# print("           LETS   START            ")
#
#
# game = int(input("Enter a number:  "))
# if game == 20:
#     print("  you won the game ...")
# elif game >= 12  or 19:
#     print("  you are near come on take down  ")
# elif game >= 21 or 25:
#     print("  you are near come on take up  ")
# else:
#     print("  Sorry you lose......")


'''
o/p
  SIMPLE NUMBER GAME   
  In this game their are some instructions 
  you need to enter a number between 1 to 100  
           LETS   START            
Enter a number:  20
  you won the game ...
'''


weight = float(input("Enter your weight: "))
unit = input("kilogram or pounds (K or P): ")

if unit == "K":
    weight = weight * 0.9
    unit = "Lbs."
    print(f"Your weight is: {weight} LBS {unit}")
elif unit == "P":
    weight = weight / 0.85
    unit = "kgs."
    print(f"Your weight is: {weight} LBS {unit})")

else:
    print("Sorry unvalied")
    
'''
o/p
Enter your weight: 44
kilogram or pounds (K or P): K
Your weight is: 39.6 LBS Lbs.


'''














