from project_errors import install_error_handler
install_error_handler()

import random
import string

pass_len = int(input("Password length: "))
all_char = string.ascii_letters + string.digits + string.punctuation
password = ""

# # While loop method uncomment to test
# while len(password) <= pass_len:
#     password = password + random.choice(all_char)

# For loop method
for i in range(pass_len):
    password += random.choice(all_char)

print("Your random password is: ", password)
input("Press Enter to exit...")
