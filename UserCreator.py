
import json
from cryptography.fernet import Fernet

# ---- Setting Pretenses ----
keygen = input("Do you want to create a new Fernet key? Y/N\n").upper()
if keygen == "Y":
    key = Fernet.generate_key()
    print(f"\nYour new key is: {key.decode()}")
    print("Keep this key somewhere safe.")
else:
    key = input("Please enter your existing key:\n").encode()
cipherSuite = Fernet(key)

# ---- Loading Existing Users ----
try:
    with open("AuthUser.json", "r") as file:
        userData = json.load(file)
except FileNotFoundError:
    userData = {
        "Users": {},
        "Admin": {}
    }

# ---- Adding Users ----
addUser = "Y"
while addUser == "Y":
    Username = input("\nPlease enter the user's email address:\n").strip().lower()
    if Username in userData["Users"]:
        print("This user already exists.")
        continue
    Password = input("Please enter the user's password:\n")

    # Encrypting password
    encryptedPassword = cipherSuite.encrypt(Password.encode())

    # Asking for admin permissions
    isAdmin = input("Should this user be an admin? Y/N\n").upper()
    while isAdmin not in ["Y", "N"]:
        isAdmin = input("Please enter Y or N:\n").upper()

    # Adding details to dictionaries
    userData["Users"][Username] = encryptedPassword.decode()
    userData["Admin"][Username] = 1 if isAdmin == "Y" else 0
    print(f"\nUser {Username} added successfully.")
    addUser = input("\nWould you like to add another user? Y/N\n").upper()

# ---- Saving JSON ----
with open("AuthUser.json", "w") as file:
    json.dump(userData, file, indent=4)
print("\nUser database updated successfully.")
