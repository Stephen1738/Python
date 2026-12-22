file = open("geek.txt", "r")

print("Filename:",file.name)#prints out file name
print("Mode:",file.mode)#prints out file mode

#print(file)#prints out the file object itself rather than the file contents

#reading the content of the file
content = file.read()
print("File contents are:")
print(content)
file.close()

##############################################################
##Writing a file
with open("geek.txt", "w") as file:
    file.write("Hello, Python!\n")
    file.write("File handling is easy with python!")

print("File written successfully")

#the with statement automatically closes the file 

#Handling exceptions when closing a file
try:
    file = open("geek.txt", "r")
    content = file.read()
    print(content)
except FileNotFoundError as e:
    print("Error:",e)
finally:
    file.close()
