from zxcvbn import zxcvbn

def check_password(password):
    return zxcvbn(password)


def generate(name_entry,pet_entry,year_entry,number_entry,generate_wordlist,wordlist_label):
    name = name_entry.get()
    pet = pet_entry.get()
    year = year_entry.get()
    number = number_entry.get()

    generate_wordlist(name, pet, year, number)

    wordlist_label.config(
        text="✅ Wordlist generated successfully!\nSaved as generated_wordlist.txt",
        fg="green"
    )