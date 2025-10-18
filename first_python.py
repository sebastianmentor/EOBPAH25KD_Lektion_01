"""Det här är mitt program som gör något roligt!"""

THIS_IS_A_CONSTANT = 42

print("Hello world!", "My name is Sebastian")
print("This is a message from below!")
print("This is small letters".upper())

text_from_user = input("Write something!")
print(text_from_user)

# new_number = input("Enter a number: ")
# print(f"You enter {new_number} and that it is a number is {new_number.isdigit()}")

# Det här är en kommentar!
THIS_IS_A_CONSTANT = "new value"

a = "Hejsan"
b = 42
c = a
print(id(a), id(c))
print(c)
a = "nytt meddelande"
print(c)
