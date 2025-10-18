# == , <= , >= , != , > , <
# and, or , not

# if, elif och else 
age = 33
length = 14
word = "banan"

regn = True
paraply = True

if regn and paraply:
    print("Du kommer vara torr!")
elif regn and not paraply:
    print("Du kommer bli blöt!")


if length > 11:
    print("Min if-sats var sann!")
    if word == "banan":
        print("banan")

elif 42 < age:
    print("Någon är gammal!")

else:
    print("Det här körs alltid om ovan är falskt!")


tom_sträng = ""

if not tom_sträng:
    print("Vi har en sträng som inte är tom!")

text = "Hejsan"

if text:
    print("Något var här!")

