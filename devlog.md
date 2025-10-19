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


