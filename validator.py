class UserInputValidator:

    def validate_positive_integers(self, values):
        positive_integers = []

        for value in values:
            try:
                number = int(value)

                if number > 0:
                    positive_integers.append(number)

            except ValueError:
                continue

        self.display_message()
        return positive_integers

    def display_message(self):
        print("Validation completed.")