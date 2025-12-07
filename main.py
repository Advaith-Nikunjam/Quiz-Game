print("Hai buddy! Welcome to my quiz game.")
ready = input("are you ready to play? ")
if ready.lower() != "yes":
    print("If you want to play enter 'yes'!")
    quit()
print("Welcome to Game!")
print("Important Rules for Game")
print("There are a total of 5 questions in this game")
print("If you answer one question you will get 2 marks and if one question is wrong you will lose 0.5 marks")

print("Lets start the game champ!")

score = 0
pos = 0
neg = 0

answer = input("What is the national animal of India? ")
if answer.lower() == "tiger":
    print("✅Hurray, correct answer!")
    score+=2
    pos+=1
else:
    print("❌Sorry dude! Its wrong. Never Lose hope, Go for next!")
    score-=0.5
    neg+=1


answer = input("In which Indian state is the city of Kochi located? ")
if answer.lower() == "kerala":
    print("✅Hurray, correct answer!")
    score+=2
    pos+=1
else:
    print("❌Sorry dude! Its wrong. Never Lose hope, Go for next!")
    score-=0.5
    neg+=1


answer = input("What is the currency of India? ")
if answer.lower() == "rupee" or answer.lower() == "rupees":
    print("✅Hurray, correct answer!")
    score+=2
    pos+=1
else:
    print("❌Sorry dude! Its wrong. Never Lose hope, Go for next!")
    score-=0.5
    neg+=1


answer = input("Kerala is famous for its beautiful__________. ")
if answer.lower() == "backwater" or answer.lower() == "backwaters":
    print("✅Hurray, correct answer!")
    score+=2
    pos+=1
else:
    print("❌Sorry dude! Its wrong. Never Lose hope, Go for next!")
    score-=0.5
    neg+=1


answer = input("What is H2O commonly known as? ")
if answer.lower() == "water":
    print("✅Hurray, correct answer!")
    score+=2
    pos+=1
else:
    print("❌Sorry dude! Its wrong. Never Lose hope, Go for next!")
    score-=0.5
    neg+=1

"\033[32mThis is green text\033[0m"
print("\033[32mHurray champ! You made it till end\033[0m")
print("\033[31mLets analyse your scores\033[0m")
print(f"\033[33mYou attended a total of 5 questions, in which {pos} are correcct and {neg} are wrong.\033[0m")
print(f"\033[031mYour final score is {score}\033[0m")
print(f"\033[032mYour question correct percentage is {((pos*100)/5)}%\033[0m")
print(f"\033[032mYour Final mark percentage is {((score*100)/10)}%\033[0m")
print(" ")
print("Your Game ends here dude, You did it very well!")
print("For the time being bye bye Bro. See you later!")