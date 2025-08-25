# File Handling in Python

This project demonstrates basic **file handling operations** in Python, including:
- Creating a new file
- Writing into a file
- Reading from a file
- Implementing error handling with `try-except-finally`

---

## 📂 Features
- Creates a new file named `newfile.pdf` and writes plain text into it.
- Attempts to read from an existing file named `myfile.txt`.
- Handles errors such as:
  - File not found (`FileNotFoundError`)
  - Any other unexpected errors
- Ensures files are properly closed using `finally`.

---

## 🛠️ Code Example
```python
# creating a new file
file = open("newfile.pdf", "w")

# writing into the file
file.write("hello, this is my first attempt in file handling.\n")

# error handling
try:
    # opening a file
    file = open("myfile.txt", "r")
    content = file.read()
    print(content)
except FileNotFoundError:
    print("File not found")
except Exception as e:
    print("Error:", e)
finally:
    file.close()
```

---

## 🚀 How to Run
1. Make sure you have **Python 3.x** installed.
2. Save the script as `file_handling.py`.
3. Place the script in a folder (optionally, add a `myfile.txt` to test reading).
4. Run the script:
   ```bash
   python file_handling.py
   ```

---

## ⚠️ Notes
- The file `newfile.pdf` will be created, but it contains plain text (not an actual formatted PDF).
- If `myfile.txt` does not exist, the script will output `"File not found"`.
- Be careful when writing files: `open(..., "w")` will overwrite existing content.

---

## 📖 Learnings
This script is a beginner-friendly introduction to:
- File operations in Python (`open`, `read`, `write`)
- Exception handling (`try-except-finally`)
- Good practices for file management
