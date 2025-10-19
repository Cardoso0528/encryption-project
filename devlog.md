# Development Log

## October 19, 2025 8:13AM

## I apologize for starting late i had 3 midterms this weeka and completely forgot about the poject.
I do sincerely apologize.

## Project Overview
Building a system with three programs that communicate through pipes
 1)Logger - Records the activity on what is happening in the system, and includes time stamps.
 2) Encrytpion - This porgram will handle the encryption, and also the decryption using vigenere cipher
 3) Driver Program - main ui that launches and makes sure the other programs are running


## Python

## Logger:
Input: User input or from a log file
Operation: reads log messages until it reads QUIT
Output: "YYYY-MM-DD HH:MM [ACTION] MESSAGE"

## Encryption 
Pass - this is the encryption passkey
Encrpt - Encrypts the text using the vigenere cipher
Decrypt - Decrypts the text using the same vigenere cipher
Quit - Exits the program

Output: Result- Command Succeded
	Error - Command Failed

## Driver:
Input: Log file name as the argument

password:  Sets passkey
encrypt: Encrypts the string input
decrypt: decrypts the string output
quit: sends quit to the child process


## Thought Process for Log program

October 19, 2:16 PM

1) The logger must check for the user input and check for the file name in our system
2) If the logger cannot read the file name  we must ouput and error and exit
3) I must make a log_file that appends all the actions that are happening

4) now for the actual logic of the logging
	I must read until quit command.
	I must skip the empty lines
	I neen to take in the action and message, but it will be easier to handle if i split them
	I need to record the timestamp as well,
	Now i need to write whole log entry in to the log file
	Then finally close the log file

## I am having errors with the action it is not picking up the aciton
 - Possible errors:
	 maybe it is splitting wrong with the actions and messsage
	 maybe some blank spaces causing it to have errors
 - Solution : It was reading an extra blank space so i had to strip the line before spliting

## Ending session, I am going for some lunch, I debugged and finished the first logger program.
I did encounter some problems but i fixed them.I had a test run with my logger and it is now working as intended. Next session i first need to break down what my goal is for the program, and then
start with individual parts like i did with the logger.
