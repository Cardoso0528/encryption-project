\# Development Log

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





## Thought Process for Encryption Program

October 19,  5:42 PM
Came back from lunch forgot to commit my last changes.

1) Research what the Vigenere Cipher is
	Only works for text, and the key is to convert the albhabet into numbers 0-25.
	Then you use the equation Encyption = (Input + key) mod 26
	and to decrypt you must use Decreyption = ( Encryption - Key) mod 26)
2)First we need to be able to take standard input from the command line
	-Similar to logger for the first couple of steps,split command, skip empty lines, etc..

3)we need a bunch of if statements with each of the function calls
	-pass: Set the paskey
	-Encrypt: Need Function for encrypt, functions need to take in the argument and
	the passkey that was set.Needs Pass prior to running encrypt
	- Decrypt: Function will also take in argument and the passkey. Also required pass to be 
	ran beforehand.
	- Quit: quits the prgram

2)First lets make the Encrypt Function
	-Lets make the encryption code
		- need to keep track of the position for the key
		- also need to keep track of the position of the original char
		-I need to convert the text that is inputed into a number in order to use the equation
		-I am able to convert only the char so i need a loop to loop through each character
		-In the loop i will have a single char, so i can apply it to the equation
		-from the loop i need somewhere to store the chars acfter they have been encrypted
		so i can print it out, also need to change it back into a char

	-Lets make the decrytion code
		- Similar to decrypt, i need to keep track of my index
		- also need to keep trak of the char im deciphering
		- convert the encrypted text into a number
		- I also need a loop for decrypt each char
		- I also need an array to store the decrypted chars after decryption

Problems:

I am having issues with the decryption it is not return it back to me
	- Potenttial Issues:
		- could be something wrong with the equation
		- could be something with the text it is receiving
		- could just be an outputerror
		- double check the key position
	- Solution: after debugging there was an issue with the input. To make sure the input was
	consistent i just made it all upper so it could be easier to decrypt. Now it is doing what
	its supposed to. Also added some flush statements just to ensure enverything is sent out
	as soon as it is encrypted/decrypted.

End Session: Going for dinner, I have accomplised to finish the encrypt script. I had some problems
but after some time debugging i found the problem and succcessfully debug it



## Thought Process for Driver Program

October 19,  5:42 PM

## Thought Process for Driver Program

October 19, 7:53 PM

1)Need to use subprocess  similar to program given to us for logger and encrypt 
 	-use pipes so it can talk to both child processes
	-driver controlls both the logger and enrypt programs

2)first lets plan out how the driver is going to work
	-driver takes the log file name for the logger
	-driver then needs to launch Logger.py and Encrypt.py as subprocesses
	-feed the logfile name into the Logger
	-Driver needs to make sure which child to call
	-then log all the actions made into logger

3)We need double check the driver relationship with encrypt and logger
	- send PASS to Encrypt, log action to Logger
	- send ENCRYPT to Encrypt, log result in Logger
	- send DECRYPT to Encrypt, log result to Logger  
	- send QUIT to both Encrypt and Logger, then exit also Driver

Actual Code:
	1)first set up the same parsing of the action
	2)Then lauch both child processes
	3)create the pipes so the programs can communicate
	4)Make a loop to read user commands
	5)determine what childs is being called
	6)read outcomes from Encrypt and print them out
	7)send entries to Logger for all actions that happend
	8)when quit is called close both programs and also driver
	9)make sure to handle history as well, should display both the encrypted and decrypted
	10) dont show password

5) Things to watch out for
	- Need to flush after every write to pipes or messages won't send
	- Must handle errors if child processes crash
	- Need to read responses from Encrypt before continuing
	- Logger doesn't send responses, just writes to file
	- Make sure to close all pipes and wait for processes to terminate on quit

Problems:

There was so many debugging problems.
First the history, i did not know how to implement this at first but i needed to first make an array to
 keep track of the history, then i added the user input and also results from the encrypt/decrypt.

 Another issue I was running into was the pipes were not communicating correctly,
 at times the pipes would be giving me different outputs because i would connect them wrong.

 Another thing I almost forgot to implement is that i was also storing the password in the history

 Additionally, i forgot the loger does not send responses it just writes to the file
 so it was at first waiting for a response from the logger process, and not get anything because its a logger

 Finally, also almost forgot i need to handle errors if a child crashes, but also adjusted to that 
 by adding exception, blocks

End Session: After a long day i finished all three progrms. I succesfully ran and implemented the encryption program.
I think my driver program could of been a little simpler, but i was not sure if we needed to handle endge cases.
ulitmatley happy with this last log, and final result of the project.