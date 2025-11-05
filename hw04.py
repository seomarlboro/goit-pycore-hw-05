from typing import Callable, Dict, List, Tuple

def input_error(func: Callable) -> Callable: 
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        
        except ValueError:
            return "❌ Error: Please provide required arguments. Format: [command] [name] [phone]]'"
        
        except KeyError:
            return "❌ Error: Contact not found in the dictionary."
        
        except IndexError:
            return "❌ Error: Not enough arguments for the command."
    
    return inner

@input_error
def add_contact(args: List[str], contacts: Dict[str, str]) -> str:
    if len(args) < 2:
        raise ValueError("Name and phone number required")
    
    name = args[0]
    phone = args[1]
    
    contacts[name] = phone
    return f"✅ Contact '{name}' with number '{phone}' successfully added."


@input_error
def delete_contact(args: List[str], contacts: Dict[str, str]) -> str:
    # Перевіряємо, чи передано ім'я
    if len(args) == 0:
        raise IndexError("Enter the name of the contact to delete.")
    
    name = args[0]
    
    # Спробуємо видалити контакт
    del contacts[name]
    return f"✅ Contact '{name}' successfully deleted."


@input_error
def show_phone(args: List[str], contacts: Dict[str, str]) -> str:
    # Перевіряємо, чи передано ім'я
    if len(args) == 0:
        raise IndexError("Enter the contact name")
    
    name = args[0]
    
    # Спробуємо знайти контакт
    phone = contacts[name]
    return f"Contact phone number '{name}' : {phone}"

@input_error
def show_all_contacts(args: List[str], contacts: Dict[str, str]) -> str:
    # Перевіряємо, чи словник не порожній
    if not contacts:
        return "The contact dictionary is empty."
    
    # Формуємо список контактів
    contact_list = "\n".join([f"  {name}: {phone}" for name, phone in contacts.items()])
    return f"All contacts:\n{contact_list}"

def main():
    contacts: Dict[str, str] = {}
    commands: Dict[str, Callable] = {
        "add": add_contact,
        "delete": delete_contact,
        "phone": show_phone,
        "all": show_all_contacts,
    }
    
    print("👋 Hello! I am a contact management bot assistant.")
    print("ℹ️ Available commands: add, delete, phone, all, exit, close\n")
    
    while True:
        try:
            user_input = input("Enter a command: ").strip()

            if user_input.lower() in ["exit", "close"]:
                print("Goodbye! The program is over.")
                break

            parts = user_input.split()
            
            if not parts:
                print("❌ Error: Enter a command\n")
                continue
            
            command = parts[0].lower()
            args = parts[1:]
            
            if command not in commands:
                print(f"❌ Error: Unknown command '{command}'\n")
                continue
            
            result = commands[command](args, contacts)
            print(f"{result}\n")
        
        except Exception as e:
            print(f"❌ Unexpected error: {str(e)}\n")

if __name__ == "__main__":
    main()
