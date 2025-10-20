import sys

def vigenere_encrypt(textinput, key):
    encrypted_arr = []
    key_index = 0
    
    #I need to convert the text that is inputed into a number in order to use the equation
    #I am able to convert only the char so i need a loop to loop through each character
    for char in textinput:
        if char.isalpha():
            #need to keep track of the position for the key so i can apply it to the equation
            key_pos = ord(key[key_index % len(key)].upper()) - ord('A')
            #also need to keep track of the position of the original char so i can apply it to the equation#
            textinput_pos = ord(char.upper()) - ord('A')  
                      
            #In the loop i will have a single char, so i can apply it to the equation
            encrypted_pos = (textinput_pos + key_pos) % 26

            #turn the number back into a char
            encrypted_char = chr(encrypted_pos + ord('A'))
            
#from the loop i need somewhere to store the chars acfter they have been encrypted so i can print it out later
            encrypted_arr.append(encrypted_char)
            key_index += 1
    
    return ''.join(encrypted_arr)


def vigenere_decrypt(decrypttext, key):
    decrypted_arr = []
    key_index = 0

     #I also need a lofor decrypt each char
    for char in decrypttext:
        if char.isalpha():

            # also need to keep trak of the char im deciphering
            key_pos = ord(key[key_index % len(key)].upper()) - ord('A')
            #convert the char into a number so i can apply it to the equation
            cipher_pos = ord(char.upper()) - ord('A')
           
            
            # use the decrypt equation
            decrypted_pos = (cipher_pos - key_pos) % 26
            #convert the number back into a char
            decrypted_char = chr(decrypted_pos + ord('A'))
            
            # I also need an array to store the decrypted chars after decryption
            decrypted_arr.append(decrypted_char)
            key_index += 1
    
    return ''.join(decrypted_arr)

def main():
    passkey = None
    
#2)First we need to be able to take standard input from the command line
    while True:
               # -Similar to logger for the first couple of steps,split command, skip empty lines, etc..

        try:
            line = sys.stdin.readline()
            if not line:
                break
            line = line.strip()
            
            # ignore empty lines
            if not line:
                continue
            
            # take in the command and argument
            parts = line.split(None, 1)
            if len(parts) == 0:
                continue

            #upper case the command
            command = parts[0].upper()
            #take in the argument
            if len(parts) > 1:
                argument = parts[1]
            else:
                argument = ""
            
            #2)Now we need a bunch of if statements with each of the function calls
            #pass: Set the paskey
            if command == "PASS":
                if argument:
                    passkey = argument
                    print("RESULT")
                    sys.stdout.flush()
                else:
                    print("Error Set Passkey First")
                    sys.stdout.flush()
        #Encrypt: Need Function for encrypt, functions need to take in the argument and
        #the passkey that was set.Needs Pass prior to running encrypt
            elif command == "ENCRYPT":
                if passkey is None:
                    print("ERROR Password not set")
                    sys.stdout.flush()
                elif not argument:
                    print("ERROR No text to encrypt")
                    sys.stdout.flush()
                else:
                    encrypted = vigenere_encrypt(argument, passkey)
                    print(f"RESULT {encrypted}")
                    sys.stdout.flush()
             #Decrypt: Function will also take in argument and the passkey. Also required pass to be    
             #ran beforehand.
            elif command == "DECRYPT":
                if passkey is None:
                    print("ERROR Password not set")
                    sys.stdout.flush()
                elif not argument:
                    print("ERROR No text to decrypt")
                    sys.stdout.flush()
                else:
                    decrypted = vigenere_decrypt(argument, passkey)
                    print(f"RESULT {decrypted}")
                    sys.stdout.flush()
            # Quit: quits the program
            elif command == "QUIT":
                break

            #Edge case, commad is not valid
            else:
                print(f"ERROR command: {command}")
                sys.stdout.flush()
        
        #Edge case, error in the program
        except Exception as e:
            print(f"ERROR {e}")
            sys.stdout.flush()

if __name__ == "__main__":
    main()