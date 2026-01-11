from ascii_art import logo
print(logo)
print("Welcome to Caesar Cipher")
alphabets = [
    'a','b','c','d','e','f','g','h','i','j',
    'k','l','m','n','o','p','q','r','s','t',
    'u','v','w','x','y','z'
]


def caesar(shift_direction, original_text, shift_amount):
    cipher_text = ""


    for letter in original_text:
        if shift_direction == 'encode':
            shifted_position = alphabets.index(letter) + shift_amount
        else:
            shifted_position = alphabets.index(letter) - shift_amount
        shifted_position %= len(alphabets)
        cipher_text += alphabets[shifted_position]
    print(f"Her is the {shift_direction}d result: {cipher_text}")

should_end = False

while not should_end:
    direction = input("Type 'encode' to encrypt, type 'decode' to decrypt: \n").lower()
    text = input("Type your message: \n").lower()
    shift = int(input("Type the shift value: \n"))


    caesar(direction, text, shift)
    restart = input("Type 'yes' if you want to go again. Otherwise type 'no'.\n")
    if restart == 'no':
        should_end = True
        print("Thank you for playing!")

