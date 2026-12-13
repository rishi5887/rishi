contacts = {}
while True:

    print("\nPhone book--")
    print("1:Add contact:")
    print("2:View contact:")
    print("3:Search contact:")
    print("4:Delete contact:")
    print("5:Exit:")

    choice = input("\nEnter the choice you want:")

    #ADD CONTACT
    if choice == "1":
        name = input("Enter the name of the user:")
        phone = input("Enter the phone number:")

        contacts[name] = phone
        print("Contact saved successfull!")

    #VIEW CONTACT
    elif choice == "2":
        print("\nCONTACTS: ")
        if not contacts:
            print("No contacts found")
        else:
            for name , phone in contacts.items():
                print(f"{name} ➡️ {phone}")


    # SEARCH FOR A CONTACT
    elif choice == "3":
        name = input("Enter the name you want to search:")
        if name in contacts:
            print(f"{name} ➡️ {contacts[name]}")
            print("Contact found!")
        else:
            print("No contact found")
    #DELETE A CONTACT
    elif choice == "4":
        d_name = input("Enter the name of the contact to delete:")
        if d_name in contacts:
            del contacts[name]
            print("Contact deleted successfulllllyyyyyyy!")
        else:
            print("contact not found")
    elif choice == "5":
        print("Thank you!")
        break
    else:
        print("invalid")