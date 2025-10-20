import sys
import subprocess

class EncryptionDriver:
    #1)First i need to initialize the driver with the log file name
    def __init__(self, log_file_name):
        self.log_file_name = log_file_name
        self.history = []  #i need to keep track of all the strings for the history command
        self.logger_process = None  #this will hold the logger child process
        self.encrypt_process = None  #this will hold the encrypt child process

    #2)Then lauch both child processes
    #3)create the pipes so the programs can communicate
    def start_processes(self):
        try:
            #start the logger process and feed it the log file name
            self.logger_process = subprocess.Popen(
                ['python', 'Logger.py', self.log_file_name],
                stdin=subprocess.PIPE,
                text=True,
                bufsize=1
            )

            # start the encryption process and feed it the log file name
            self.encrypt_process = subprocess.Popen(
                ['python', 'Encrypt.py'],
                stdin=subprocess.PIPE,
                stdout=subprocess.PIPE,
                text=True,
                bufsize=1
            )

            # log the start of the driver program
            self.log("START", "Driver program started")

        except Exception as e:
            #edge case, error starting the child processes
            print(f"Error starting processes: {e}")
            sys.exit(1)

    #7)send entries to Logger for all actions that happend
    #then i need a function to log the actions that happen in the driver program
    def log(self, action, message):
        if self.logger_process and self.logger_process.stdin:
            try:
                self.logger_process.stdin.write(f"{action} {message}\n")
                self.logger_process.stdin.flush()
            except Exception as e:
                print(f"Error logging: {e}")

    #6)read outcomes from Encrypt and print them out
    # send the command to encrypt
    def encrypt_command(self, command):
        if self.encrypt_process and self.encrypt_process.stdin:
            try:
                self.encrypt_process.stdin.write(f"{command}\n")
                self.encrypt_process.stdin.flush()
                response = self.encrypt_process.stdout.readline().strip()
                return response
            except Exception as e:
                print(f"Error communicating with encryption process: {e}")
                return f"ERROR {e}"
        return "ERROR Encryption process not available"

    #i need a function to get a new string from the user
    def get_string(self, prompt_type):
        text = input(f"Enter {prompt_type}: ").strip()
        #make sure the input is all letters
        if not text.isalpha():
            print("Error: Input must contain only letters")
            return None
        return text.upper()

    #function to let the user select from history instead of typing new string
    def select_history(self):
        if len(self.history) == 0:
            print("History is empty.")
            return None

        #display all the items in history so the user can pick one
        print("\nHistory:")
        for i, item in enumerate(self.history, 1):
            print(f"{i}. {item}")
        print("0. Enter new string")

        #get the users choice and make sure its valid
        try:
            choice = int(input("Select number: ").strip())
            if choice == 0:
                return self.get_string("text")
            elif 1 <= choice <= len(self.history):
                return self.history[choice - 1]  #return the item they selected
            else:
                print("Invalid selection.")
                return None
        except ValueError:
            print("Invalid input.")
            return None

    # make a function to get the history or a new string
    def History_New(self, prompt_type):
        if len(self.history) == 0:
            print("\nHistory is empty")
            return self.get_string(prompt_type)

        print("\n1. Enter new string")
        print("2. Select from history")
        choice = input("Select 1 or 2: ").strip()

        #if the choice is 1, get a new string
        if choice == "1":
            return self.get_string(prompt_type)
        #if the choice is 2, select from history
        elif choice == "2":
            return self.select_history()
        else:
            print("Invalid choice. Try again")
            return self.get_string(prompt_type)

    #handle the password command
    def cmd_password(self):
        print("Set Password: ")
        password = self.History_New("password")

        if password:
            response = self.encrypt_command(f"PASS {password}")

            # log password command but dont log the actual password for security
            self.log("PASSWORD", "Password set")

            if response.startswith("RESULT"):
                print("Password set successfully.")
            else:
                print(f"Error: {response}")

    #handle the encrypt command
    def cmd_encrypt(self):
        print("\nEncrypt: ")
        text = self.History_New("text to Encrypt")

        if text:
            # add to history if its new so they can reuse it later
            if text not in self.history:
                self.history.append(text)

            #send the encrypt command to the encrypt process
            response = self.encrypt_command(f"ENCRYPT {text}")

            # log the encryption
            self.log("ENCRYPT", text)

            #check if the encryption was succesful
            if response.startswith("RESULT"):
                result = response.split(None, 1)[1] if len(response.split(None, 1)) > 1 else ""
                print(f"Encrypted: {result}")

                # add result to history so user can decrypt it later
                if result and result not in self.history:
                    self.history.append(result)

                # log the result
                self.log("RESULT", result)
            else:
                #edge case, encryption failed
                print(f"Error: {response}")
                self.log("ERROR", response)

    #handle the decrypt command, similar to encrypt but reversed
    def cmd_decrypt(self):
        print("\nDecrypt: ")
        text = self.History_New("text to decrypt")

        if text:
            # add to history if its new
            if text not in self.history:
                self.history.append(text)

            #send decrypt command to the encrypt process
            response = self.encrypt_command(f"DECRYPT {text}")

            # log the decryption
            self.log("DECRYPT", text)

            #check if decryption worked
            if response.startswith("RESULT"):
                result = response.split(None, 1)[1] if len(response.split(None, 1)) > 1 else ""
                print(f"Decrypted: {result}")

                # add result to history
                if result and result not in self.history:
                    self.history.append(result)

                # log the result
                self.log("RESULT", result)
            else:
                #edge case, decryption failed
                print(f"Error: {response}")
                self.log("ERROR", response)

    #display all the items in history for the current session
    def cmd_history(self):
        print("\nHistory:")
        if len(self.history) == 0:
            print("No history")
        else:
            #loop through and print each item with a number
            for i, item in enumerate(self.history, 1):
                print(f"{i}. {item}")

    #8)when quit is called close both programs and also driver
    #handle the quit command, need to close both child processes properly
    def cmd_quit(self):
        print("\nProgram Exiting")

        #log that we are quitting
        self.log("QUIT", "Driver program exiting")

        # send QUIT to encryption process
        if self.encrypt_process and self.encrypt_process.stdin:
            try:
                self.encrypt_process.stdin.write("QUIT\n")
                self.encrypt_process.stdin.flush()
                self.encrypt_process.wait(timeout=2)
            except Exception as e:
                #edge case, process already closed or error
                print(f"Error closing encryption process: {e}")
                self.encrypt_process.terminate()

        # send QUIT to logger process
        if self.logger_process and self.logger_process.stdin:
            try:
                self.logger_process.stdin.write("QUIT\n")
                self.logger_process.stdin.flush()
                self.logger_process.wait(timeout=2)
            except Exception as e:
                #edge case, error closing logger
                print(f"Error closing logger process: {e}")
                self.logger_process.terminate()

        print("Goodbye!")

    #print the menu so the user knows what commands they can use
    def print_menu(self):
        print("\n" + "="*40)
        print("Encryption System")
        print("="*40)
        print("1. password  - Set encryption password")
        print("2. encrypt   - Encrypt text")
        print("3. decrypt   - Decrypt text")
        print("4. history   - Show history")
        print("5. quit      - Exit program")
        print("="*40)

    #main program loop, this keeps running until user quits
    def run(self):
        #start the child processes first before doing anything
        self.start_processes()

        print("\nWelcome to the Encryption System!")

        #4)Make a loop to read user commands
        #loop forever until user enters quit
        while True:
            self.print_menu()
            #1)first set up the same parsing of the action
            command = input("\nEnter command: ").strip().lower()

            #5)determine what childs is being called
            #check which command the user entered and call the right function
            if command == "password" or command == "1":
                self.cmd_password()
            elif command == "encrypt" or command == "2":
                self.cmd_encrypt()
            elif command == "decrypt" or command == "3":
                self.cmd_decrypt()
            elif command == "history" or command == "4":
                self.cmd_history()
            elif command == "quit" or command == "5":
                self.cmd_quit()
                break  #exit the loop
            else:
                #edge case, invalid command
                print("Invalid command. Please try again.")

def main():
    #1) Check if log file name was provided as command line argument
    if len(sys.argv) != 2:
        print("Usage: python driver.py <logfile>")
        sys.exit(1)

    log_file_name = sys.argv[1]

    #2) Create the driver and run it
    driver = EncryptionDriver(log_file_name)

    try:
        driver.run()
    except KeyboardInterrupt:
        #edge case, user interrupted program
        print("\n\nInterrupted by user.")
        driver.cmd_quit()
    except Exception as e:
        #edge case, error in the program
        print(f"\nError: {e}")
        driver.cmd_quit()

if __name__ == "__main__":
    main()
