# Password Vault Simulator

website = input("Enter Website Name: ")
username = input("Enter Username: ")
password = input("Enter Password: ")

file = open("password_vault.txt", "a")

file.write("Website: " + website + "\n")
file.write("Username: " + username + "\n")
file.write("Password: " + password + "\n")
file.write("---------------------\n")

file.close()

print("\nSaved Successfully\n")

print("Saved Records:\n")

file = open("password_vault.txt", "r")
print(file.read())
file.close()