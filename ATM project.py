# ATM project

correct_username = "khan"
correct_pin = "2006"

attempts = 3

balance = float(input("enter your balance : "))

while attempts > 0:
    username = input("enter your username : ")
    pin = input("enter yor pin code : " )

    if correct_username == username and correct_pin == pin:
        print("login successfull...")
        break
    else:
        attempts -= 1
        print("wrong username or password")
        print("remaining attempt : ",attempts)

if attempts == 0:
    print("account block. because of many attempts.")

while True:
    print("----ATM MENU----")
    print("1.  check balance :")
    print("2. deposit money :")
    print("3. withdraw money :")
    print("4. exit :")

    choice = input("enter your choice (1-4)  :  ")


    if choice == '1':
        print(f"your current balance is :${balance}")

    elif choice == '2':
        deposit = float(input("enter your deposit amount :"))
        if deposit > 0:
            balance += deposit
            print(f"{deposit} deposited succes sfully.now balance: ${balance}")
        else:
            print("invalid amount")
        
    elif choice == '3':
        withdraw = float(input("enter your withdraw amount : "))
        if withdraw > balance:
            print("Insufficient balance!")
        elif withdraw <= 0:
            print("invalid amount!")
        else:
            balance -= withdraw
            print(f"{withdraw} withdraw successfully. now balance is ${balance}")
    elif choice == '4':
        print("thank you for using ATM. Goodbye!")
        break
    else:
        print("invalid choice : please enter 1-4:")
             