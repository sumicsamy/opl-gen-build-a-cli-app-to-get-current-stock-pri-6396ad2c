def print_welcome(name):
    """Prints a welcome message for the given name"""
    print(f"Welcome, {name}!")


class CLI:
    def __init__(self, config):
        self.config = config

    def run(self):
        """Runs the main CLI application"""
        self.print_welcome("User")

    def print_welcome(self, name):
        """Prints a welcome message for the given name"""
        print(f"Welcome, {name}!")

    def handle_input(self):
        """Handles user input and executes the appropriate command"""
        while True:
            user_input = input("Enter command or type 'exit' to quit: ")
            if user_input.lower() == 'exit':
                break
            # Add command handling logic here
            print(f"Command '{user_input}' not recognized")

    def display_help(self):
        """Displays help information for the CLI commands"""
        print("Available commands:")
        print("- help: Displays this help message")
        print("- exit: Exits the program")
