#Functions to calculate the product of 2 numbers

M = int(input("Enter the first number: "))
N = int(input("Enter the second number: "))

#Function 1 to calculate the product of 2 numbers using 1 iteration
def product1():
      print(M * N)

product1()

#Function 2 to calculate the product of 2 numbers using N iterations. The no. of iterations is equal to the second number. 
def product2():
      product=0
      for i in range(N):
            product+=M
      print(product)
product2()
