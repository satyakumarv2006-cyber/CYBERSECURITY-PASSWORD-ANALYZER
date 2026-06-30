# ----------------------------------------
# Custom Wordlist Generator
# ----------------------------------------

def generate_wordlist(name, pet, year, number):

    words = []

    # Remove extra spaces
    name = name.strip()
    pet = pet.strip()
    year = str(year)
    number = str(number)

    # Basic combinations
    words.extend([
        name,
        name.lower(),
        name.upper(),
        name.capitalize(),

        pet,
        pet.lower(),
        pet.upper(),
        pet.capitalize(),

        year,
        number
    ])

    # Name combinations
    words.extend([
        name + year,
        name + number,
        name + "@123",
        name + "123",
        name + "@",
        name + "#",
        name + "$",
        name + "!",
        name + year + "@",
        name + year + "#",
        name + year + "!",
        name + number + "@",
        name + number + "#",
        name + number + "!"
    ])

    # Pet combinations
    words.extend([
        pet + year,
        pet + number,
        pet + "@123",
        pet + "123",
        pet + "@",
        pet + "#",
        pet + "!"
    ])

    # Mixed combinations
    words.extend([
        name + pet,
        pet + name,
        name + pet + year,
        pet + name + year,
        name + pet + number,
        pet + name + number,
        name + "_" + pet,
        pet + "_" + name,
        name + "." + pet,
        pet + "." + name
    ])

    # Leetspeak combinations
    words.extend([
        name.replace("a", "@"),
        name.replace("a", "4"),
        name.replace("e", "3"),
        name.replace("i", "1"),
        name.replace("o", "0"),

        pet.replace("a", "@"),
        pet.replace("a", "4"),
        pet.replace("e", "3"),
        pet.replace("i", "1"),
        pet.replace("o", "0")
    ])

    # Remove duplicate passwords
    words = list(set(words))

    # Save to file
    with open("generated_wordlist.txt", "w") as file:
        for word in sorted(words):
            file.write(word + "\n")

    return words