"""
This script provides a function to get password input from the user,
masking each character with a '#' as it is typed.

It handles backspace and the Enter key to complete the input.
The code is designed to work on both Windows and Unix-like operating systems.
"""

import sys
import os

def get_masked_password(prompt="Enter your password: ", mask_char='*'):
    """
    Prompts the user for a password and masks the input with a specified character.

    Args:
        prompt (str): The message to display to the user.
        mask_char (str): The character to use for masking the input.

    Returns:
        str: The password string entered by the user.
    """
    # Print the prompt to the console.
    print(prompt, end='', flush=True)

    password_chars = []
    
    # Check the operating system to determine the correct library for
    # non-echoing, character-by-character input.
    if os.name == 'nt':  # Windows
        import msvcrt
        while True:
            # Read a single character from the keyboard without echoing it.
            char = msvcrt.getwch()

            if char in ('\r', '\n'):
                # Enter key was pressed. End the input process.
                print()  # Print a newline for a clean break.
                break
            elif char == '\x08':  # Backspace key
                if password_chars:
                    # Remove the last character from our list.
                    password_chars.pop()
                    # Erase the last mask character from the console.
                    sys.stdout.write('\b \b')
                    sys.stdout.flush()
            else:
                # Add the character to our list and print the mask character.
                password_chars.append(char)
                sys.stdout.write(mask_char)
                sys.stdout.flush()
    else:  # Unix-like (Linux, macOS)
        import tty
        import termios
        # Get the current terminal settings.
        file_descriptor = sys.stdin.fileno()
        old_settings = termios.tcgetattr(file_descriptor)
        
        try:
            # Set the terminal to "raw" mode to read single characters without echoing.
            tty.setraw(sys.stdin.fileno())
            while True:
                # Read a single character from the keyboard.
                char = sys.stdin.read(1)

                if char in ('\r', '\n'):
                    # Enter key was pressed.
                    print()
                    break
                elif char == '\x7f':  # Backspace key
                    if password_chars:
                        password_chars.pop()
                        sys.stdout.write('\b \b')
                        sys.stdout.flush()
                else:
                    password_chars.append(char)
                    sys.stdout.write(mask_char)
                    sys.stdout.flush()
        finally:
            # Always restore the original terminal settings.
            termios.tcsetattr(file_descriptor, termios.TCSADRAIN, old_settings)

    # Join the characters to form the final password string.
    return "".join(password_chars)

# Example usage of the function
if __name__ == "__main__":
    my_password = get_masked_password()

    # You can also change the mask character.
    # secret_key = get_masked_password(prompt="Enter your secret key: ", mask_char='*')
    # print(f"Your secret key is: {secret_key}")
