score = int(input("Enter the score: "))
def grade(score):
    if (score < 0 or score > 100):
        print("Invalid")
    else:
        if (score >= 80):
            print("You scored an A yay!")
        elif (score < 80 and score >= 70):
            print("B")
        elif(score < 70 and score >= 60):
            print("C")
        elif(score < 60 and score >= 50):
            print("D")
        elif(score < 50 and score >= 40):
            print("E")
        else:
            print("F")

grade(score)
