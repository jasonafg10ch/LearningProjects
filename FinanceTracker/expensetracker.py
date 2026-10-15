from expense import Expense

def main():
    print ("Running Expense Tracker!")
    expense_file_path="expenses.csv"
    budget=2222
    while (True):
        # Write Expense
        expense=inputexpense()
        print ()

        # Write to File
        writetofile(expense,expense_file_path)
        print()

        # Read File
        readfile(expense_file_path,budget)
        print()
        
        y=input("Would you like to Put more Entries? (Y/N): ")
        if (y!="Y"):
            break

def inputexpense():
    print ("Getting User Expense")
    exp_name= input("Enter Expense Name: ")
    exp_amount= float(input("Enter Expense Name: "))
    print (f"You've enter {exp_name} and {exp_amount}")

    exp_categories=[    
        "🍔 Food",
        "🏡 Housing",
        "🎉 Fun",
        "🏫 School",
        "🕵️  Misc"   
    ]

    while (True):
        print ("Select A Category: ")
        for i,cat in enumerate(exp_categories):
            print (f"{i+1}. {cat}")

        try:
            ind=int(input(f"Enter a Category Number [1-{len(exp_categories)}]: "))-1
        except Exception:
            ind=-1

        if ind in range(len(exp_categories)):
            new_expense=Expense(name=exp_name, category=exp_categories[ind], amount=exp_amount)
            return new_expense
        
        else:
            print ("INVALID CATEGORY")

def writetofile(expense,expense_file_path):
    print (f"Saving User Expense: {expense} to {expense_file_path}")
    with open(expense_file_path,"a",encoding="utf-8") as f:
        f.write(f"{expense.name},{expense.amount},{expense.category}\n")    

def readfile(expense_file_path,budget):
    print ("Summarizing User Expense")
    expenses=[]
    with open (expense_file_path,'r',encoding="UTF-8") as f:
        lines=f.readlines()
        for line in lines:
            stripped_line=line.strip()
            expname,expamount,expcategory = stripped_line.split(',')
            line_expense=Expense(name=expname,category=expcategory,amount=float(expamount))
            expenses.append(line_expense)

    amount_by_category= {}
    for i in expenses:
        key=i.category
        if key in amount_by_category:
            amount_by_category[key]+=i.amount
        else:
            amount_by_category[key]=i.amount

    total=0
    for key,amount in amount_by_category.items():
        total+=amount
        print (f'  {key}: ${amount:.2f}')

    print (f"You've Spent ${total:.2f} in total")
    print (f"Remaining Budget is ${(budget-total):.2f}")


if __name__ == "__main__":
    main()