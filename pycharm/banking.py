account = {
   "acc_holder" :"unknown",
    "balance" : 15500,
    "atm_pin" : "5887",
    "acc_type" : "savings"
}
print("----ACCOUNT ENQUIRY----")
pin = input("Enter your pin:")
if  pin == account["atm_pin"]:
    while True:
        print("----MENU----")
        print("1.BALANCE:")
        print("2.DEPOSIT AMOUNT:")
        print("3.WITHDRAWAL:")
        print("4.ACCOUNT DETAILS:")
        print("5.EXIT")

        choice = input("Enter your choice:")
        if choice == "1":
            print("your balance is:",account["balance"])
        elif choice == "2":
            amount = float(input("Enter the amount you want to deposit:"))
            if amount > 0:
                account["balance"] = account["balance"]+amount
                print("money deposit successful!")
        elif choice == "3":
            w_amount = float(input("Enter the amount of withdrawal:"))
            account["balance"] = account["balance"] - w_amount
            print("Withdrawal successful!")
        elif choice == "4":
            print("Account type",account["acc_type"])
        elif choice == "5":
            print("Thank you")
            break
        else :
            print("invallid choice")
else:
    print("invalid pin")