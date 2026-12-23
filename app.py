combine_contact = {}
list_contact = []
def main():
    name = input("Enter your name: ")
    phone_no = input("Enter your phone number: ")
    while True:
        choice = input("Enter your choice in numbers(1- add|2-list|3-search|4-delete): ")
        match choice:
            case '1':
                add(name, phone_no)
            case '2':
                print(list())
            case '3':
               ser_name = input("Enter the name to search: ")
               print(search(ser_name))
            case '4':
                del_name = input("Enter the name to delete: ")
                delete(del_name)
            case _:
                exit("Invalid choice. Exiting the program.")

def add(name,phone):
    combine_contact[name] = phone
    add_contact_list(combine_contact)

def add_contact_list(combine_contact):
    list_contact.append(combine_contact)
    
def list():
    return list_contact

def search(name):
    return combine_contact.get(name)

def delete(name):
    if name in combine_contact:
        del combine_contact[name]

if __name__ == "__main__":
    main()