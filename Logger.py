import sys
from datetime import datetime

def main():
    # 1) check for user input of the log file name
    if len(sys.argv) != 2:
        print("Name of Log File:", file=sys.stderr)
        sys.exit(1)
    log_file_name = sys.argv[1]
    
    #2) If the logger cannot read the file name  we must ouput and error and exit
    #3) I must make a log_file that appends all the actions that are happening
    try:
        log_file = open(log_file_name, 'a')
    except Exception as e:
        print(f"Error couldnt open file: {e}", file=sys.stderr)
        sys.exit(1)
    
 #4) now for the actual logic of the logging
    while True:
        try:
            line = sys.stdin.readline()

            # I must skip the empty lines
            if not line:
                break
            #I need to take in the action and message, but it will be easier to handle if i split them
            line = line.strip()
            if not line:
                continue
            parts = line.split(None, 1)
            if len(parts) == 0:
                continue
            action = parts[0]

            if len(parts) > 1:
                message = parts[1]
            else:
                message = ""

            # I must read until quit command.
            if action == "QUIT":
                break

            # I need to record the timestamp as well, i will format it as YYYY-MM-DD HH:MM
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")

        #Now i need to write whole log entry in to the log file
            log_entry = f"{timestamp} [{action}] {message}\n"
            log_file.write(log_entry)
            log_file.flush() 
            
        except Exception as e:
            print(f"Error processing log message: {e}", file=sys.stderr)
    
    #Then finally close the log file
    log_file.close()

if __name__ == "__main__":
    main()