n = int(input("Enter a number (try 5 or 12): "))
guess = input("Guess its binary: ")

input("Binary. Press Enter to reveal the answer...")
print(" decimal:", n, "-> binary:", bin(n)[2:])
print("Your guess:", guess)

input("AND - both bits must be 1. Press Enter to reveal the answer...")
print(" 12 =", bin(12)[2:])
print(" 10 =", bin(10)[2:])
print(" 12 & 10 =", 12 & 10)

input("OR - at least one bit must be 1. Press Enter to reveal the answer...")
print(" 12 | 10 =", 12 | 10)

input("NOT - flips the bits. Press Enter to reveal the answer...")
print(" 12 =", bin(12)[2:])
print(" NOT 12 =", ~12 & 0xFF)

input("XOR - bits must be different. Press Enter to reveal the answer...")
print(" 12 ^ 10 =", 12 ^ 10)

input("Left Shift - shifts bits to the left. Press Enter to reveal the answer...")
print(" 12 << 1 =", 12 << 1, " your guess:", guess)

input("Right Shift - shifts bits to the right. Press Enter to reveal the answer...")
print(" 12 >> 1 =", 12 >> 1, " your guess:", guess)
