from Ques import Quest
import random
import json
def main():
    with open ("QuestionList.json",'r') as f:
        question_bank=json.load(f)

    print ("Welcome To The Quiz!!!")
    while (True):
        print ("Pick an option: \n 1. Play Quiz\n 2. View Leaderboard\n 3. Exit")
        y=input("Enter an option:")
        print()
        if (y!="1" and y!="2" and y!="3"):
            print ("Invalid!")
        else:
            if y=='1':
                name,score=playquiz(question_bank)
                savescore(name,score)
            if y=='2':
                seeleaderboard()
            if y=="3":
                break;

def savescore(name,score):
    with open("leaderboard.csv",'a')as f:
        f.write(f"{name},{score}\n")
    print("Score successfully saved to leaderboard")
    input("Input any key to go back to main menu: ")
    print()

def playquiz(question_bank):
    name=input("PLEASE ENTER YOUR USERNAME: ")
    question_list=[]
    random.shuffle(question_bank)
    score=0
    for i in question_bank:
        question_list.append(Quest(question=i["question"],option=i['options'],answer=i['answer']))
    for i in range(10):
        print(f"THIS IS QUESTION {i+1}:")
        print(question_list[i].question)
        for j in range(len(question_list[i].option)):
            print (f"{chr(j+65)}. {question_list[i].option[j]}")
            if (question_list[i].option[j])==question_list[i].answer:
                Anskey=chr(j+65)
        Ans=(input("Please input your answer: ")).upper()
        if (Ans==Anskey):
            print("CORRECT")
            score+=10
        else:
            print("WRONG")

    print("CONGRATULATIONS FOR COMPLETING THE QUIZ")
    print(f"You have earned {score} points")
    return name,score

def seeleaderboard():
    quiz={}
    with open("leaderboard.csv",'r') as f:
        lines=f.readlines()
        for line in lines:
            name,score=line.strip().split(',')
            if name in quiz:
                quiz[name]=max(quiz[name],score)
            else:
                quiz[name]=score
    clean={}
    for name,score in quiz.items():
        clean[score]=name
    print("Here are the ranks!")
    i=1
    for score in sorted(clean, reverse=True):
        name=clean[score]
        print (f"{i}. {name}  {score}")
    print()

    input("Input any key to go back to main menu")





    

if __name__ == "__main__":
    main()
