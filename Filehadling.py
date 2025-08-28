import tkinter as tk
from tkinter import ttk, messagebox, filedialog, scrolledtext
import os

class FileExceptionHandler:
    def __init__(self, root):
        self.root = root
        self.root.title("File Handling and Exception Handling")
        self.root.geometry("900x700")
        self.root.configure(bg='#f0f8ff')
        
        # Initialize variables
        self.file_path = tk.StringVar()
        self.modified_content = ""
        
        self.create_widgets()
        
    def create_widgets(self):
        # Main frame
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(5, weight=1)
        
        # Title
        title_label = ttk.Label(main_frame, text="File Handling and Exception Handling", 
                               font=("Arial", 16, "bold"), foreground="#2c3e50")
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # File selection
        ttk.Label(main_frame, text="File Path:", font=("Arial", 10)).grid(row=1, column=0, sticky=tk.W, pady=5)
        path_entry = ttk.Entry(main_frame, textvariable=self.file_path, width=50)
        path_entry.grid(row=1, column=1, sticky=(tk.W, tk.E), padx=(5, 5), pady=5)
        
        browse_btn = ttk.Button(main_frame, text="Browse", command=self.browse_file)
        browse_btn.grid(row=1, column=2, padx=(5, 0), pady=5)
        
        # Buttons for file operations
        btn_frame = ttk.Frame(main_frame)
        btn_frame.grid(row=2, column=0, columnspan=3, pady=10)
        
        read_btn = ttk.Button(btn_frame, text="Read File", command=self.read_file)
        read_btn.grid(row=0, column=0, padx=5)
        
        process_btn = ttk.Button(btn_frame, text="Process Content", command=self.process_content)
        process_btn.grid(row=0, column=1, padx=5)
        
        write_btn = ttk.Button(btn_frame, text="Write Modified File", command=self.write_file)
        write_btn.grid(row=0, column=2, padx=5)
        
        clear_btn = ttk.Button(btn_frame, text="Clear", command=self.clear_content)
        clear_btn.grid(row=0, column=3, padx=5)
        
        # Text areas
        ttk.Label(main_frame, text="Original Content:", font=("Arial", 10)).grid(row=3, column=0, sticky=tk.W, pady=(10, 5))
        self.original_text = scrolledtext.ScrolledText(main_frame, width=80, height=15, wrap=tk.WORD)
        self.original_text.grid(row=4, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        
        ttk.Label(main_frame, text="Modified Content:", font=("Arial", 10)).grid(row=5, column=0, sticky=tk.W, pady=(10, 5))
        self.modified_text = scrolledtext.ScrolledText(main_frame, width=80, height=15, wrap=tk.WORD)
        self.modified_text.grid(row=6, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        
        # Status bar
        self.status_var = tk.StringVar()
        self.status_var.set("Ready")
        status_bar = ttk.Label(main_frame, textvariable=self.status_var, relief=tk.SUNKEN, anchor=tk.W)
        status_bar.grid(row=7, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(10, 0))
        
    def browse_file(self):
        file_path = filedialog.askopenfilename(
            title="Select a file",
            filetypes=(("Text files", "*.txt"), ("Python files", "*.py"), ("All files", "*.*"))
        )
        if file_path:
            self.file_path.set(file_path)
            self.status_var.set(f"Selected file: {os.path.basename(file_path)}")
    
    def read_file(self):
        file_path = self.file_path.get()
        if not file_path:
            messagebox.showerror("Error", "Please select a file first.")
            return
            
        try:
            with open(file_path, 'r') as file:
                content = file.read()
                self.original_text.delete(1.0, tk.END)
                self.original_text.insert(tk.END, content)
                self.status_var.set(f"Successfully read {os.path.basename(file_path)}")
        except FileNotFoundError:
            messagebox.showerror("Error", f"The file '{file_path}' was not found.")
            self.status_var.set("Error: File not found")
        except PermissionError:
            messagebox.showerror("Error", f"You don't have permission to read '{file_path}'.")
            self.status_var.set("Error: Permission denied")
        except IsADirectoryError:
            messagebox.showerror("Error", f"'{file_path}' is a directory, not a file.")
            self.status_var.set("Error: Path is a directory")
        except Exception as e:
            messagebox.showerror("Error", f"An unexpected error occurred: {str(e)}")
            self.status_var.set(f"Error: {str(e)}")
    
    def process_content(self):
        original_content = self.original_text.get(1.0, tk.END)
        if not original_content.strip():
            messagebox.showwarning("Warning", "No content to process. Please read a file first.")
            return
            
        # Simple processing: convert to uppercase and add line numbers
        lines = original_content.split('\n')
        processed_lines = []
        for i, line in enumerate(lines, 1):
            if line.strip():  # Only process non-empty lines
                processed_lines.append(f"{i}: {line.upper()}")
            else:
                processed_lines.append("")
        
        self.modified_content = '\n'.join(processed_lines)
        self.modified_text.delete(1.0, tk.END)
        self.modified_text.insert(tk.END, self.modified_content)
        self.status_var.set("Content processed successfully")
    
    def write_file(self):
        if not self.modified_content:
            messagebox.showwarning("Warning", "No modified content to write. Please process the content first.")
            return
            
        file_path = filedialog.asksaveasfilename(
            title="Save modified file",
            defaultextension=".txt",
            filetypes=(("Text files", "*.txt"), ("All files", "*.*"))
        )
        
        if not file_path:
            return
            
        try:
            with open(file_path, 'w') as file:
                file.write(self.modified_content)
            self.status_var.set(f"Successfully wrote to {os.path.basename(file_path)}")
            messagebox.showinfo("Success", f"File saved successfully as {file_path}")
        except PermissionError:
            messagebox.showerror("Error", f"You don't have permission to write to '{file_path}'.")
            self.status_var.set("Error: Permission denied")
        except Exception as e:
            messagebox.showerror("Error", f"An unexpected error occurred: {str(e)}")
            self.status_var.set(f"Error: {str(e)}")
    
    def clear_content(self):
        self.original_text.delete(1.0, tk.END)
        self.modified_text.delete(1.0, tk.END)
        self.modified_content = ""
        self.status_var.set("Content cleared")

if __name__ == "__main__":
    root = tk.Tk()
    app = FileExceptionHandler(root)
    root.mainloop()