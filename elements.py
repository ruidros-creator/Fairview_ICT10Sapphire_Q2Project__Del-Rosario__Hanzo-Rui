from pyscript import document

# First 20 elements: symbol -> (name, atomic number, category)
ELEMENTS = {
    "H": ("Hydrogen", 1, "Nonmetal"), "He": ("Helium", 2, "Noble gas"),
    "Li": ("Lithium", 3, "Alkali metal"), "Be": ("Beryllium", 4, "Alkaline earth metal"),
    "B": ("Boron", 5, "Metalloid"), "C": ("Carbon", 6, "Nonmetal"),
    "N": ("Nitrogen", 7, "Nonmetal"), "O": ("Oxygen", 8, "Nonmetal"),
    "F": ("Fluorine", 9, "Halogen"), "Ne": ("Neon", 10, "Noble gas"),
    "Na": ("Sodium", 11, "Alkali metal"), "Mg": ("Magnesium", 12, "Alkaline earth metal"),
    "Al": ("Aluminum", 13, "Post-transition metal"), "Si": ("Silicon", 14, "Metalloid"),
    "P": ("Phosphorus", 15, "Nonmetal"), "S": ("Sulfur", 16, "Nonmetal"),
    "Cl": ("Chlorine", 17, "Halogen"), "Ar": ("Argon", 18, "Noble gas"),
    "K": ("Potassium", 19, "Alkali metal"), "Ca": ("Calcium", 20, "Alkaline earth metal"),
}

# Look up by symbol OR by name (case-insensitive)
LOOKUP = {}
for symbol, info in ELEMENTS.items():
    LOOKUP[symbol.lower()] = (symbol,) + info
    LOOKUP[info[0].lower()] = (symbol,) + info

def check_element(event):
    query = document.querySelector("#first-name").value.strip().lower()
    found = query in LOOKUP
    symbol, name, number, category = LOOKUP.get(query, ("", "", 0, ""))

    messages = {
        True: f"{name} ({symbol}) - Atomic Number {number} - {category}",
        False: f"Sorry, '{query}' is not in the element list (H to Ca).",
    }
    classes = {True: "has-result success", False: "has-result error"}

    out = document.querySelector("#result-area")
    out.innerText = messages[found]
    out.className = classes[found]
