# This is a (possibly temporary) menu via the terminal for the stellar pipeline

import time
from pathlib import Path
from data_clean import clean_data

file_path = Path("data/cleaned_data.xlsx")

# Open

def opening():
    if file_path.exists():
        print("all good")
    else:
        print("cleaning data...")
        clean_data()  # Call the function to clean data if the file doesn't exist

    print("----------------------------------------------------")

    print("Welcome to the Spacial Object Classification Program!")
    time.sleep(2)
    
    print("This program will help you with classification of multiple spacial objects.")
    time.sleep(2)
    
    print("Please select an option from the menu below:")
    time.sleep(1)
    
    
def menu():
    
    print("1. Classify Data")
    print("2. Exit")
    
    choice = input("Enter your choice (1 or 2): ")
    
    
    if choice == "1":
        print("You have selected to classify data.")
        time.sleep(1)
        # Call the function to classify data here
        
    elif choice == "2":
        print("Exiting the program. Goodbye!")
        time.sleep(1)
        exit()
        
    else:
        print("Invalid choice. Please try again.")
        time.sleep(1)
        menu()  # Call the function again for a valid choice
        
        

if __name__ == "__main__":
    opening()
    menu()