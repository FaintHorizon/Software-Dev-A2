import json
from cryptography.fernet import Fernet
keygen = input("do you want to create a new fernet key Y/N\n")
if keygen = ("Y"):
    key = Fernet.generate_key()
else:
    key = str(input("Please enter your key\n"))
#print("Welcome to the user creator")
#Username = str(input("Please Enter the email address you want to add\n"))
Password = str(input("Please Enter the Password you want to add\n"))
#isAdmin = bool(input("Please Enter if the new user is an admin\n"))

print (f"Here is key --#  {key}  #--")
cipherSuite = Fernet(key)
hashedPassword = cipherSuite.encrypt(b"Password")
print (hashedPassword)