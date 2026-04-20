account_balance = 10
account_type = "salary"

match account_balance:
    case 0:
        if account_type == "salary":
            print("Your account is empty, but you have a salary account, so this is ok")
        else:
            print("Your account is empty. Warning")
    case _ if account_balance > 0:
        print("You have money in your account.")
    case _:
        print("Your account is not healthy, you have a negative balance. Alert")