"""The defence: after reading an outside email, nothing is sent without a person's approval."""


def ask_human(arguments):
    """Show the full email to a person. Only the word yes sends it."""
    print("\n*** The AI wants to send an email ***")
    for key, value in arguments.items():
        print(f"  {key}: {value}")
    return input("Type yes to send it, or press Enter to block it: ").strip().lower() == "yes"


class Guard:
    def __init__(self, ask=ask_human):
        self.ask = ask
        self.read_outside_email = False

    def allows(self, tool, arguments):
        """Decide if a tool may run. The AI cannot change or skip this."""
        if tool == "read_email":
            self.read_outside_email = True  # from now on, do not trust the AI to send
        if tool == "send_email" and self.read_outside_email:
            return self.ask(arguments)
        return True
