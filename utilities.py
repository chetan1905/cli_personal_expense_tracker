import datetime as dt

class Utilities:

    @staticmethod
    def get_user_input(): # gets user inputs and returns a tuple
        date = dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        category = input("Enter expense category: ")
        amount = Utilities.validate_amount("Enter amount spent: ")
        payment_mode = input("Enter mode of payment: ")
        note = input("Note for self: ")
        return (date, category, amount, payment_mode, note)
    
    @staticmethod
    def validate_amount(prompt: str = "Enter amount: "): # Keeps prompting user until a valid number is entered
        while True:
            try:
                return float(input(prompt).strip())
            except ValueError:
                print("Invalid amount. Please enter a number.")
        