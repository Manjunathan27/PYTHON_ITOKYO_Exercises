input=int(input("Enter the choice : "))
match(input):
    case 1:
        print("New ticket")
    case 2:
        print("Cancel ticket")
    case 3:
        print("View Ticket")
    case _:
        print("Invalid Choice")