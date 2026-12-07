# Caesar's cipher is a substitution cipher that shifts each letter in plaintext by a fixed number of positions in the alphabet.
# Example: With a shift of 3, "abc" becomes "def", while "xyz" becomes "abc" (wrapping around the end).

alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n',
                'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

logo = """           
 ,adPPYba, ,adPPYYba,  ,adPPYba, ,adPPYba, ,adPPYYba, 8b,dPPYba,  
a8"     "" ""     `Y8 a8P_____88 I8[    "" ""     `Y8 88P'   "Y8  
8b         ,adPPPPP88 8PP"""""""  `"Y8ba,  ,adPPPPP88 88          
"8a,   ,aa 88,    ,88 "8b,   ,aa aa    ]8I 88,    ,88 88          
 `"Ybbd8"' `"8bbdP"Y8  `"Ybbd8"' `"YbbdP"' `"8bbdP"Y8 88   
            88             88                                 
           ""             88                                 
                          88                                 
 ,adPPYba, 88 8b,dPPYba,  88,dPPYba,   ,adPPYba, 8b,dPPYba,  
a8"     "" 88 88P'    "8a 88P'    "8a a8P_____88 88P'   "Y8  
8b         88 88       d8 88       88 8PP""""""" 88          
"8a,   ,aa 88 88b,   ,a8" 88       88 "8b,   ,aa 88          
 `"Ybbd8"' 88 88`YbbdP"'  88       88  `"Ybbd8"' 88          
              88                                             
              88           
"""

should_continue = True

print(logo)

def caesar(original_text, shift_amount, cipher_direction):
    """Determines whether to encrypt or decrypt based on the cipher direction."""
    output_text = ""
    if cipher_direction == "decode":
        shift_amount *= -1  # Negate the shift for decoding

    for letter in original_text:
        if letter not in alphabet:
            output_text += letter  # Non-alphabet characters are added unchanged
        else:
            shift_position = alphabet.index(letter) + shift_amount
            shift_position %= len(alphabet)  # Wrap around if it goes past 'z' or before 'a'
            output_text += alphabet[shift_position]

    print(f'Here is the {cipher_direction}d result: {output_text}')
    
    
while should_continue:
    direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n"
                  ).lower()
    text = input("Type your message:\n").lower()
    shift = int(input("Type the shift number:\n"))
    
    caesar(original_text=text, shift_amount=shift, cipher_direction=direction)
    
    restart = input("Type 'yes' if you want to go again. Otherwise type 'no'.\n").lower()

    if restart == "no":
        should_continue = False
        print("Goodbye")