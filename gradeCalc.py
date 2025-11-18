print("-------------- Grade Calculator--------------")

class calculation:
    def _show_(Score):
        if 100 >= Score > 90:
            print("Your grade is A")
        elif 90>= Score > 80:
            print("Your grade is B")    
        elif 80>= Score > 70:
            print("Your grade is C")
        elif 70>= Score > 60:
             print("Your grade is D")
        elif 50>= Score >= 0 :
            print("Your grade is F")
        else:
            print("Invalid score!")

try:
    user_input = input("Enter your score: ")
    Score = float(user_input)
    calculation._show_(Score)
except ValueError:
    print("Please enter a number between 0-100")

print("---------------------------------------------")
