# --- Print ---                    
name = "Anya"
score = 95
print("Student:", name, "Score:", score)                # commas
print(name + " got " + str(score))                      # concatenation
print("Student: {} | Score: {}".format(name, score))    # format()
print(f"{name} scored {score} points")                  # f-string (recommended)
price = 59
print(f"The price is {price:.2f} dollars")              # f-string with 2 decimals

# --- Assignment ---
x = 10
a, b = 1, 2
a, b = b, a   # swap
print(a, b)

# --- Arithmetic ---
print(3 + 5)    # add
print(7 // 3)   # floor division
print(7 % 3)    # modulo
print(2 ** 3)   # power

# --- String operations ---
greet = "Hi " + "Bob"
echo = "ha" * 3
print(greet, echo)

# --- Comparisons & booleans ---
print(5 > 3, 5 == 3, 5 != 3)
print(True and False, True or False, not True)

# --- Type check & conversion ---
print(type(42), type("hello"))
print(int("5") + 2, float("3.14"), str(100))

# --- Input ---
# user = input("Enter your name: ")
# print("Hello", user)

# --- None ---
result = None
print(result is None)