def check_fast_lane(mins_left, total_items, has_pass):
    if has_pass:
        return "Fast lane approved"
    if mins_left < 10 and total_items <= 3:
        return "Fast lane approved"
    else:
        return "Use regular line"

def main():
    print("=== Cafeteria Fast Lane Assistant ===")
    print()

    try:
        mins = int(input("Enter minutes left before class starts: "))
        item_count = int(input("Enter number of items to purchase: "))
    except ValueError:
        print("Invalid input! Please enter numbers only.")
        return

    user_pass = input("Do you have a teacher's pass? (yes/no): ").strip().lower()
    is_teacher_pass = user_pass == "yes"

    status = check_fast_lane(mins, item_count, is_teacher_pass)

    print()
    if status == "Fast lane approved":
        print("Result:", status)
    else:
        print("Result:", status, "(You have", mins, "minutes left and", item_count, "items)")

if __name__ == "__main__":
    main()