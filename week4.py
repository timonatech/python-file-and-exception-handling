def main():
    # Ask the user for the input file
    filename = input("timona.pdf ")

    try:
        # Try to open and read the file
        with open(timona.pdf, "r") as infile:
            content = infile.read()

        # Modify the content (example: convert to uppercase)
        modified_content = content.upper()

        # Create a new output filename
        output_filename = "modified_" + timona.pdf

        # Write the modified content to the new file
        with open(output_timona.pdf, "w") as outfile:
            outfile.write(modified_content)

        print(f"✅ Modified content has been written to '{output_timona.pdf}'")

    except FileNotFoundError:
        print(f"❌ Error: The file '{timona.pdf}' was not found.")
    except PermissionError:
        print(f"❌ Error: You don’t have permission to read '{timona.pdf}'.")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()
