#create function to validate IP addresses (one octet)
"""
def validate ():
    num1 = input (" please enter the first octet(0 -255): ")
    if int(num1) < 0:
        print ("invalid , too low")
    elif int(num1) > 255 :
        print ("invlid, too high ")
    else :
        print (f"valid octet", {num1})
"""



# ip_validator.py — Step 2: full IP validation
def validate():
    ip = input("Enter an IP address (e.g. 192.168.1.1): ")
    # Check if there are exactly 4 parts
    parts = ip.split(".")
    if len(parts) != 4:
       print("Invalid — an IP must have exactly 4 parts")
       return()
# Loop through each part to check if it's valid
    for part in parts:
        # Check if the part is a valid number (prevents crashes from letters)
        if not part.isdigit():
            print("Invalid — IP address must contain only numbers")
            return
         # Convert to integer and check the range (0 to 255)
        num = int(part)
        if num < 0 or num > 255:
            print("Invalid — each part must be between 0 and 255")
            return
    # If the loop finishes without returning, the IP is perfectly valid!
    print("IP address is valid")
    IP_type(ip)

def IP_type(IP_Address):
    if IP_Address.startswith("10.") or IP_Address.startswith("192.168.") or (IP_Address.startswith("172.") and 16 <= int(IP_Address.split(".")[1]) <= 31):
        print("Private IP address")
    else:
        print("Public IP address")
    

# Private IP ranges (used inside home/office networks):
# 10.x.x.x        → private
# 172.16–31.x.x   → private
# 192.168.x.x     → private
# Everything else → public
 
              
def main():
    validate()
    

if __name__ == "__main__":
   main()


"""           
parts = ip.split(".")  # splits "192.168.1.1" → ["192","168","1","1"]

if len(parts) != 4:
    print("Invalid — an IP must have exactly 4 parts")
else:
    # YOUR TASK: check each part is a valid number 0-255
    # Hint: use int(parts[0]), int(parts[1]), etc.
    # Hint: use if/elif/else for each check
    # Hint: if ALL 4 parts pass, print "Valid IP"
    pass  # remove this line when you write your code

"""
