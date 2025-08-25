   
#creating a new file
file = open("newfile.pdf", "w")

#writing into the file
file.write("hello, this is my first attempt in file handling.\n")

#error handling
try:
    #opening a file
    file = open("myfile.txt", "r")
    content = file.read()
    print(content)
except FileNotFoundError:
    print("File not found")
except Exception as e:
    print("Error:", e)
finally:
    file.close() 
