
# CS111 Computer Systems Quiz

score = 0
print("WELCOME TO CS111 QUIZ")
print("Answer each question using A, B, C or D.")
print()

# QUESTION 1
print("1. Which mechanism helps prevent stale data when a DMA controller transfers data to memory?")
print("A. Virtual memory paging")
print("B. Branch prediction")
print("C. Cache coherency protocol")
print("D. Instruction pipelining")

answer = input("Your answer: ").strip().upper()

if answer == "C":
    print("Correct!")
    score = score + 1
elif answer == "A" or answer == "B" or answer == "D":
    print("Incorrect. The correct answer is C.")
else:
    print("Invalid input. Please use A, B, C or D.")

print()

# QUESTION 2
print("2. Which type of memory is volatile and temporarily holds data the CPU uses?")
print("A. SSD")
print("B. Optical disc")
print("C. RAM")
print("D. ROM")

answer = input("Your answer: ").strip().upper()

if answer == "C":
    print("Correct!")
    score = score + 1
elif answer == "A" or answer == "B" or answer == "D":
    print("Incorrect. The correct answer is C.")
else:
    print("Invalid input. Please use A, B, C or D.")

print()

# QUESTION 3
print("3. What is the decimal value of the binary number 10110?")
print("A. 18")
print("B. 22")
print("C. 20")
print("D. 26")

answer = input("Your answer: ").strip().upper()

if answer == "B":
    print("Correct!")
    score = score + 1
elif answer == "A" or answer == "C" or answer == "D":
    print("Incorrect. The correct answer is B.")
else:
    print("Invalid input. Please use A, B, C or D.")

print()

# QUESTION 4
print("4. What is the primary role of an operating system process scheduler?")
print("A. Allocating CPU time")
print("B. Formatting storage drives")
print("C. Compiling source code")
print("D. Encrypting network traffic")

answer = input("Your answer: ").strip().upper()

if answer == "A":
    print("Correct!")
    score = score + 1
elif answer == "B" or answer == "C" or answer == "D":
    print("Incorrect. The correct answer is A.")
else:
    print("Invalid input. Please use A, B, C or D.")

print()

# QUESTION 5
print("5. What does DNS primarily do?")
print("A. Compresses web page images")
print("B. Assigns physical MAC addresses")
print("C. Blocks unauthorized port scans")
print("D. Translates domain names into IP addresses")

answer = input("Your answer: ").strip().upper()

if answer == "D":
    print("Correct!")
    score = score + 1
elif answer == "A" or answer == "B" or answer == "C":
    print("Incorrect. The correct answer is D.")
else:
    print("Invalid input. Please use A, B, C or D.")

# FINAL RESULTS

print("QUIZ RESULTS")


print("Your score is:", score, "out of 5")

if score >= 4 and score <= 5:
    print("Excellent work! You understand the topics very well.")
elif score >= 2:
    print("Good effort! Keep practising.")
else:
    print("You need more practice. Don't give up!")

print("Thank you for taking the CS111 quiz!")

