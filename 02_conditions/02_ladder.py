account_balance = 0
account_type = "salary"

if account_balance > 0:
    print("You have money in your account.")
elif account_balance == 0:
    if account_type == "salary":
        print("Your account is empty, but you have a salary account, so this is ok")
    else:
        print("Your account is empty. Warning")
else:
    print("Your account is not healthy, you have a negative balance. Alert")