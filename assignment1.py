# Q1 ADD TWO NUMBERS 

a = 10 
b = 30
print(a + b)

# Q2 Find if conditions are obeyed or not 
a = 7
b = 3
if (a < 10 and a>b):
    print("True")
else :
    print("False")

# Q3 Check the conditions
a = 20
b = 34
if(a%10==0 and b%10==0):
    print(True)
if (a%10==0 or b%10==0):
    print(True)
else:
    print(False)

# Q4 First digit of four digit number
n = 1028
digits = []
for digit in str(n):
    digits.append(int(digit))
print("First Digit: ",digits[0])

# Q5 Last digit of 4digit number
n = 2233
digits = []
for digit in str(n):
    digits.append(int(digit))
print("Last Digit: ",digits[3])

# Q6 Find the remainder
a = 5
b = 17
print("The Ramainder is:", b%a)

# Q7 Multiply two numbers 
a = 10
b = 12
print("Product is:",a*b)

# Q8 Marks Calculator
shyam_A = 90
shyam_B = 86
shyam_C = 91
sum=shyam_A+shyam_B+shyam_C
print("Total marks:",sum)
print("Average marks:",sum/3)