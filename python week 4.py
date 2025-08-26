def read_and_modify_file():
    # Ask user for the filename
    filename = input("python file.py: ")

    try:
        # Try to open and read the file
        with open('python file.py', 'r') as file:
            content = file.read()
            print("\n File read successfully!")

        # Modify the content (e.g., convert to uppercase)
        modified_content = content.upper()

        # Create a new filename for the modified content
        new_filename = "modified_" + filename

        # Write the modified content to the new file
        with open('New code.py', 'w') as new_file:
            new_file.write(modified_content)
            print(f"Modified content written to '{new_filename}'")

    except FileNotFoundError:
        print("Error: The file does not exist.")
    except IOError:
        print(" Error: The file could not be read or written.")
    except Exception as e:
        print(f"Unexpected error: {e}")

# Run the function
read_and_modify_file()