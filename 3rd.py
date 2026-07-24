# Create Account

new_username = input("Create Username: ")
new_password = input("Create Password: ")

print("Account Created Successfully!")

# Login 

username = input("Enter Username: ")
password = input("Enter Password: ")

if username == new_username and password == new_password:
    print("Login Successful")
else:
    print("Invalid Username or Password")