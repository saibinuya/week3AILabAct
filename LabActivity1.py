def check_borrowing(is_overdue, user_status):
    if is_overdue:
        return "Not allowed: overdue books"
    elif user_status == "suspended":
        return "Not allowed: suspended account"
    elif user_status == "active":
        return "Borrowing allowed"
    else:
        return "Not allowed: invalid status"

def main():
    borrower_count = 0

    print("=== Welcome to Aliah's Library Kiosk ===")

    while True:
        print()
        student_name = input("Enter student name (or type 'exit' to quit): ").strip()
        
        if student_name.lower() == "exit":
            break
            
        overdue_choice = input("Do you have overdue books? (yes/no): ").strip().lower()
        has_overdue_books = overdue_choice == "yes"

        account_status = input("Enter your status (active/suspended): ").strip().lower()
        
        try:
            qty_requested = int(input("How many books do you want to borrow? "))
        except ValueError:
            print("Invalid input! Please enter a valid number of books next time.")
            continue
            
        status_check = check_borrowing(has_overdue_books, account_status)

        if status_check == "Borrowing allowed":
            if qty_requested <= 0:
                print("Notice: You requested 0 or negative books. No borrowing was processed.")
            elif qty_requested > 3:
                print("Warning: You can only borrow a maximum of 3 books at a time.")
                print("Success:", student_name, "is allowed to borrow 3 books.")
                borrower_count += 1
            else:
                print("Success:", student_name, "is allowed to borrow", qty_requested, "book(s).")
                borrower_count += 1
        else:
            print("Result for", student_name + ":", status_check)

    print()
    print("Kiosk Session Ended.")
    print("Total students successfully allowed to borrow:", borrower_count)

if __name__ == "__main__":
    main()