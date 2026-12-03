class InvalidRollNumberError(Exception):
    def __init__(self, message="Invalid roll number!"):
        self.message = message
        super().__init__(self.message)


def validate_roll_number(roll_number):
    if not roll_number.isdigit():
        raise InvalidRollNumberError(
            "Roll number must contain only digits."
        )

    if len(roll_number) < 3:
        raise InvalidRollNumberError(
            "Roll number must have at least 3 digits."
        )

    return True
