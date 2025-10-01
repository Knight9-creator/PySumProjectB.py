#Python Summary Assignment/Project B
u_input = 0
while True:
    try:
        u_input = int(input("Enter a number from 1 - 10: ").strip(" ").strip("."))
        if u_input > 10 or u_input < 1:
            print("Out of range, try again.")
        else:
            print("Thanks")
            break
    except ValueError:
        print("Invalid input; Please enter an integer!")