import json

def option():
    print ("---TO DO LIST---")
    print ("1. Enter Task\n 2. View Task \n 3. Mark Task As Done \n 4. Delete Task\n 5. Exit")
    return (input ("Choose an option (1-5):"))

def addtask(task):
    task.append(str(input("Enter Task: "))+" "+"[X]")
    return

def viewtask(task):
    if not task:
        print ("No Tasks Yet!")
        return
    print ("Your Tasks: ")
    for i in range(len(task)):
        print (str(i+1)+". "+task[i])
    return

def markdone(task):
    if not task:
        print ("No Tasks Yet!")
        return
    print ("Your Tasks: ")
    for i in range(len(task)):
        print (str(i+1)+". "+task[i])
    a= int(input("Enter Task to Mark done: "))
    if (a>len(task)):
        print("INVALID INPUT")
        return
    task[a-1]=task[a-1].replace('[X]','[V]')
    print("Marked as Done!")
    return task

def deletetask(task):
    if not task:
        print ("No Tasks Yet!")
        return
    print ("Your Tasks: ")
    for i in range(len(task)):
        print (str(i+1)+". "+task[i])
    a= int(input("Enter Task you Want to Delete: "))
    if (a>len(task)):
        print("INVALID INPUT")
    print("Deleted!")
    return (task.pop(a-1))

def loadtask():
    try:
        with open("tasks.json","r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []



tasks=loadtask()
while (True):
    y=int(option())
    if (y==1):
        task = addtask(tasks)
    elif (y==2):
        viewtask(tasks)
    elif (y==3):
        task = markdone(tasks)
    elif (y==4):
        task = deletetask(tasks)
    elif (y==5):
        break
    else:
        print("Please Enter a valid option: ")
    print()

with open("tasks.json", "w") as file:
    json.dump(tasks, file)