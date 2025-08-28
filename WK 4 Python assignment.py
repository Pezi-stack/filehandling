def file_processor():
    """
    Reads a file, modifies its content, and writes to a new file
    with comprehensive error handling
    """
    
    # Get input filename from user
    while True:
        try:
            input_filename = input("Enter the filename to read: ").strip()
            if not input_filename:
                print("❌ Filename cannot be empty. Please try again.")
                continue
            break
        except KeyboardInterrupt:
            print("\n👋 Operation cancelled by user.")
            return
        except Exception as e:
            print(f"❌ Unexpected error: {e}")
            return
    
    # Get output filename from user
    while True:
        try:
            output_filename = input("Enter the output filename: ").strip()
            if not output_filename:
                print("❌ Output filename cannot be empty. Please try again.")
                continue
            
            # Check if output file already exists
            try:
                with open(output_filename, 'r'):
                    overwrite = input(f"⚠️  File '{output_filename}' already exists. Overwrite? (y/n): ").lower()
                    if overwrite != 'y':
                        print("Please choose a different output filename.")
                        continue
            except FileNotFoundError:
                pass  # File doesn't exist, which is good
                
            break
        except KeyboardInterrupt:
            print("\n👋 Operation cancelled by user.")
            return
        except Exception as e:
            print(f"❌ Unexpected error: {e}")
            return
    
    # Read and process the file
    try:
        # Read the input file
        with open(input_filename, 'r', encoding='utf-8') as file:
            content = file.read()
        
        print(f"✅ Successfully read {len(content)} characters from '{input_filename}'")
        
        # Modify the content (you can customize this part)
        modified_content = modify_content(content)
        
        # Write to the output file
        with open(output_filename, 'w', encoding='utf-8') as file:
            file.write(modified_content)
        
        print(f"✅ Successfully wrote modified content to '{output_filename}'")
        print(f"📊 Original size: {len(content)} characters")
        print(f"📊 Modified size: {len(modified_content)} characters")
        
    except FileNotFoundError:
        print(f"❌ Error: The file '{input_filename}' was not found.")
    except PermissionError:
        print(f"❌ Error: Permission denied to read '{input_filename}' or write to '{output_filename}'.")
    except UnicodeDecodeError:
        print(f"❌ Error: Could not decode '{input_filename}'. The file might be binary or use a different encoding.")
    except IOError as e:
        print(f"❌ I/O Error: {e}")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")

def modify_content(content):
    """
    Modify the file content - customize this function as needed
    """
    # Example modifications:
    # 1. Convert to uppercase
    # 2. Add line numbers
    # 3. Remove extra whitespace
    
    lines = content.split('\n')
    modified_lines = []
    
    for i, line in enumerate(lines, 1):
        # Remove trailing whitespace and add line number
        cleaned_line = line.rstrip()
        numbered_line = f"{i:3d}: {cleaned_line}"
        modified_lines.append(numbered_line)
    
    return '\n'.join(modified_lines)

def alternative_modifications():
    """
    Examples of other modifications you could implement
    """
    modifications = {
        'uppercase': lambda content: content.upper(),
        'lowercase': lambda content: content.lower(),
        'title_case': lambda content: content.title(),
        'reverse_lines': lambda content: '\n'.join(content.split('\n')[::-1]),
        'remove_empty_lines': lambda content: '\n'.join(line for line in content.split('\n') if line.strip()),
    }
    return modifications

def batch_file_processing():
    """
    Advanced version for processing multiple files
    """
    files_to_process = []
    
    print("📁 Batch File Processing Mode")
    print("Enter filenames one by one (press Enter without typing to finish):")
    
    while True:
        try:
            filename = input("Enter filename: ").strip()
            if not filename:
                break
            
            # Verify file exists before adding to list
            try:
                with open(filename, 'r'):
                    files_to_process.append(filename)
                    print(f"✅ Added '{filename}' to processing list")
            except FileNotFoundError:
                print(f"❌ File '{filename}' not found. Skipping.")
            except PermissionError:
                print(f"❌ No permission to read '{filename}'. Skipping.")
                
        except KeyboardInterrupt:
            print("\n👋 Operation cancelled.")
            return
    
    if not files_to_process:
        print("No files to process.")
        return
    
    output_dir = input("Enter output directory (press Enter for current directory): ").strip()
    
    for input_file in files_to_process:
        try:
            # Process each file
            with open(input_file, 'r', encoding='utf-8') as f:
                content = f.read()
            
            modified = modify_content(content)
            
            # Create output filename
            import os
            base_name = os.path.basename(input_file)
            name, ext = os.path.splitext(base_name)
            output_file = os.path.join(output_dir, f"{name}_modified{ext}")
            
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(modified)
            
            print(f"✅ Processed: {input_file} -> {output_file}")
            
        except Exception as e:
            print(f"❌ Failed to process {input_file}: {e}")

if __name__ == "__main__":
    print("📝 File Processor with Error Handling")
    print("=" * 40)
    
    while True:
        print("\nChoose mode:")
        print("1. Single file processing")
        print("2. Batch file processing")
        print("3. Exit")
        
        try:
            choice = input("Enter choice (1-3): ").strip()
            
            if choice == '1':
                file_processor()
            elif choice == '2':
                batch_file_processing()
            elif choice == '3':
                print("👋 Goodbye!")
                break
            else:
                print("❌ Invalid choice. Please enter 1, 2, or 3.")
                
        except KeyboardInterrupt:
            print("\n👋 Operation cancelled. Goodbye!")
            break
        except Exception as e:
            print(f"❌ Unexpected error: {e}")