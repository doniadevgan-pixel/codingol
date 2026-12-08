input("XOR with 0 keeps the number. Press Enter to continue...")
print(" 5^0 = ", 5^0)
print(" 9^0 = ", 9^0)

input(" XOR with itself gives 0. Press Enter to continue...")
print(" 5^5 = ", 5^5)
print(" 9^9 = ", 9^9)

n = int(input("Enter a number (try 6 or 11): "))
guess = input(" What is 3^" + str(n) + " ^3? ")
input("XOR cancels out the 3s. Press Enter to continue...")
print( " 3^", n, " ^3 = ", 3^n^3, " your guess: ", guess)

input("XOR all numbers - pairs cancel, the odd one stays. Press Enter to continue...")
print( " list: [2, 3, 4, 3, 2] = ", 2^3^4^3^2)

n= int(input("Enter a number (try 7 or 11): "))
nums = [3, n, 5, 3, 5]
guess = input(" What number is in " + str(n) + " appers only once in the list? ")
result = 0
for x in nums:
    result ^= x
input("XOR all numbers - pairs cancel, the odd one stays. Press Enter to continue...")
print(" list: ", nums, " odd occurring number is: ", result, " your guess: ", guess)



