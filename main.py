import json
import random
import string
from pathlib import Path

class Bank:
    dataBase = "data.json"
    data = []

    try:
        if Path(dataBase).exists():
            with open(dataBase) as fileSystem:
                data = json.loads(fileSystem.read())
        else:
            print("No Such File Exist!")

    except Exception as err:
        print(f"{err}")

    @classmethod
    def __update(cls):
        with open(cls.dataBase, 'w') as fileSystem:
            fileSystem.write(json.dumps(Bank.data))

    @classmethod
    def __accountGenerate(cls):
        alpha = random.choices(string.ascii_letters, k=4)
        num = random.choices(string.digits, k=12)
        acc = alpha + num
        return "".join(acc).upper()

    # ---------------------------- Create Account ---------------------
    def createAccount(self):
        info = {
            "name" : input("Enter Your Name : "),
            "age" : int(input("Enter Your Age : ")),
            "email" : input("Enter Your Email : "),
            "mobileNo" : int(input("Enter Your Mobile No : ")),
            "pin" : int(input("Enter Your 4 Digit PIN : ")),
            "accountNo" : Bank.__accountGenerate(),
            "balance" : 0
        }

        cnf = int(input("Confirm Your Pin : "))
        if info['pin'] != cnf:
            print("PIN Not Match!")

        elif len(str(info["mobileNo"])) != 10:
            print("Please Enter Exactly 10 Digit Mobile Number")

        elif len(str(info["pin"])) != 4:
            print("PIN must be exactly 4 digits")

        elif info["age"] < 12:
            print("Sorry, You Can't Create Your Account")

        else:
            info["pin"] = int(info["pin"])
            info["mobileNo"] = int(info["mobileNo"])

            print("✅ Account has been created successfully\n")
            for i in info:
                print(f"{i} : {info[i]}")

            print("\n⚠️ Note down your account number")

            Bank.data.append(info)
            Bank.__update()
    
    # ---------------------- Check balance --------------------------------
    def check_balance(self):
        accountNo = input("Enter Your Account Number : ")
        pin = int(input("Enter Your Pin : "))

        user_data = [i for i in Bank.data if i["accountNo"] == accountNo and i["pin"] == pin]

        if not user_data:
            print("Sorry, Data Not Found")
        else:
            print(f"Total Balance : {user_data[0]['balance']}")

    # ----------------------- Deposite Money ------------------------------
    def deposite_money(self):
        accountNo = input("Enter Your Account Number : ")
        pin = int(input("Enter Your Pin : "))

        user_data = [i for i in Bank.data if i["accountNo"]==accountNo and i["pin"] == pin]

        if not user_data:
            print("Sorry, Data Not Found!")

        else:
            amount = int(input("Enter Amount You Want To Deposite : "))
            if amount > 50000 or amount <= 0:
                print("Sorry, You Only Deposite Amount Between 1 to 50000 ")

            else:
                user_data[0]['balance'] += amount
                Bank.__update()
                print("Amount deposited successfully!")

    #---------------------- Withdraw Money -----------------------------
    def withdrow_money(self):
        accountNo = input("Enter Your Account Number : ")
        pin = int(input("Enter Your Pin : "))

        user_data = [i for i in Bank.data if i["accountNo"] == accountNo and i["pin"] == pin]

        if not user_data:
            print("Sorry, Data Not Found!")

        else:
            withdraw = int(input("Enter amount you want to withdraw : "))
            if withdraw > user_data[0]['balance'] or withdraw <= 0:
                print("Sorry, You Can't Withdraw Amount")
                print(f"Your Total Balance : {user_data[0]['balance']}")

            else:
                user_data[0]['balance'] -= withdraw
                Bank.__update()
                print("Amount Withdraw Successfully!")
                print(f"Total Balance : {user_data[0]['balance']}")

    # - ------------- View Account details -----------------------
    def view_details(self):
        accountNo = input("Enter Your Account Number : ")
        pin = int(input("Enter Your Pin : ")) 

        user_data = [i for i in Bank.data if i["accountNo"] == accountNo and i["pin"] == pin]

        if not user_data:
            print("Sorry!, Data Not Found!")

        else:
            print("\n-----ACCOUNT DETAILS-----\n")
            for i in user_data[0]:
                print(f"{i} : {user_data[0][i]}")

    # ------------------------ Update account ---------------------
    def update_account(self):
        accountNo = input("Enter Your Account Number : ")
        pin = int(input("Enter Your Pin : "))

        user_data = [i for i in Bank.data if i["accountNo"] == accountNo and i["pin"] == pin]

        if not user_data:
            print("Sorry!, Data Not Found")

        else:
            print("Changes Allow Only Name, Mobile No., Email, Pin")
            newData = {
                "name" : input("Enter Your Full Name : "),
                "mobileNo" : int(input("Enter Your New Mobile Number : ")),
                "email" : input("Enter Your New Email Number : "),
                'pin' : input("Enter New Pin : ")
            }

            cnf = int(input("Confirm You PIN : "))
            if len(newData['pin']) != len(str(cnf)):
                print("Pin Not Match!")
            
            elif len(str(newData["mobileNo"])) != 10:
                print("Please Enter Exactly 10 Digit Mobile Number")

            elif len(str(newData["pin"])) != 4:
                print("PIN must be exactly 4 digits")

            else:
                if newData["name"] == "":
                    newData["name"] = user_data[0]["name"]
                if newData["mobileNo"] == "":
                    newData["mobileNO"] = user_data[0]["mobileNo"]
                if newData["email"] == "":
                    newData["email"] = user_data[0]["email"]
                if newData["pin"] == "":
                    newData['pin']  = user_data[0]["pin"]

                newData["age"] = user_data[0]["age"]
                newData["accountNo"] = user_data[0]["accountNo"]
                newData["balance"] = user_data[0]["balance"]

                if type(newData["pin"]) == str:
                    newData["pin"] = int(newData["pin"])

                for i in newData:
                    if newData[i] == user_data[0][i]:
                        continue
                    else:
                        user_data[0][i] = newData[i]

                Bank.__update()
                print("Account Details Updated Successfully!")

    # --------------------- Delete Account ---------------------------
    def delete_account(self):
        accountNo = input("Enter Your Account Number : ")
        pin = int(input("Enter Your Pin : "))

        user_data = [i for i in Bank.data if i["accountNo"] == accountNo and i["pin"] == pin]

        if not user_data:
            print("Data Not Found!")
        else:
            check = input("You Want to delete Account Y/N : ")

            if check == "Y" or check == "y":
                index = Bank.data.index(user_data[0])
                Bank.data.pop(index)
                print("Account Deleted Successfully!")

                Bank.__update()


user = Bank()

print("1 - Create Account")
print("2 - Check Balance")
print("3 - Deposite Money")
print("4 - Withdraw Money")
print("5 - View Details")
print("6 - Update Account")
print("7 - Delete Account")

res =  int(input("Tell Your Response : "))

match res:
    case 1:
        user.createAccount()
    case 2:
        user.check_balance()
    case 3:
        user.deposite_money()
    case 4:
        user.withdrow_money()
    case 5:
        user.view_details()
    case 6:
        user.update_account()
    case 7:
        user.delete_account()
    case _:
        print("Invalid Input")