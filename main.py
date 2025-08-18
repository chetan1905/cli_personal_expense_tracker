# A cli tool for tracking expenses
import database as db
class main():
    
    def __init__(self):
        self.my_db = db.Database()
        self.my_db.create_table()

    def run_cli(self):
        while True:
            print("\n----Welcome to Expense Tracker CLI----")
            print("1. Add Expense.")
            print("2. View Expense.")
            print("3. Delete Expense Record.")
            print("4. Exit.")
            option_selected = input("Select an option (1,2,3,4): ").strip()

            if option_selected == '1':
                self.my_db.add_data()
            elif option_selected == '2':
                self.my_db.view_expense()
            elif option_selected == '3':
                self.my_db.delete_expense_record()
            elif option_selected == '4':
                print("Exiting...")
                self.my_db.close_connection()
                break
            else:
                print("Invalid choice. Please select again.")


if __name__ == '__main__':

    obj = main()
    obj.run_cli()