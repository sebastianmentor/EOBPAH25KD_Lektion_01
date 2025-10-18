# finns en in operator

text = "Hejsan hoppsan! Här är det en text"

if "text" in text:
    print(f"'text' fanns i texten {text}")


if "curse" not in text:
    print("No worries!")

if 0:
    print("Nothing!")

en_variabel = True

select = "Första valet" if not en_variabel else "Andra valet"

print(select)

meddelande = ""

skicka_meddelande = meddelande or "Vi har inget att säga!"

print(skicka_meddelande)

status = "kalle anka"

match status:
    case "ok":
        print("Statusen är bra")
    case "fel":
        print("All go to hell!")
    case "fun":
        print("Allt är roligt")
    case _:
        print("Okänd status, so not good!")


new_age = 21

if 15 <new_age < 23: # 15 < new_age and new_age < 23
    print("Du är mellan 15 och 23!")