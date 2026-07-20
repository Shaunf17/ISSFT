# String: "Hi"

# Step 1: Convert characters to ASCII

#   H → 72
#   i → 105

# Step 2: Convert ASCII to Binary

#   72  → 01001000
#   105  → 01101001

# Final Binary: 01001000 01101001

#--------------------------------

#Binary Converter - www.101computing.net/binary-converter-using-python/  
  
#Binary to denary conversion  
binary = input("Input a number in binary:")  
denary = 0  
for digit in binary:  
   #A left shift in binary means x2  
   denary = denary*2 + int(digit)  
print("Your denary number is: " + str(denary))  
  
#Denary to binary conversion  
denary = int(input("Input a denary number:"))  
binary=""  
while denary>0:  
   #A left shift in binary means /2  
   binary = str(denary%2) + binary  
   denary = denary//2  
print("Your binary number is: " + binary)  

#----------------------------------------

x = "hello world"

s = [""]
print(chr())