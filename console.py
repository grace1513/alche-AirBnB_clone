class HBNBCommand(cmd.Cmd):
    """AirBnB command interpreter."""

    prompt = "(hbnb) "

    def emptyline(self):
        """Do nothing when an empty line is entered."""
        pass

    def do_quit(self, line):
        """Exit the program."""
        return True

    def do_EOF(self, line):
        """Exit the program using Ctrl+D."""
        print()
        return True
