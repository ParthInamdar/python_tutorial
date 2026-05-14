def check_password(password):
    if password == "admin123":
        return "access granted"
    else:
        return "permission denied"

pwd = input("enter password : ")
print(check_password(pwd))
