# Create and write five student records

with open("students.txt", "w") as file:
    file.write("101, Sakshi\n")
    file.write("102, Aman\n")
    file.write("103, Priya\n")
    file.write("104, Rahul\n")
    file.write("105, Neha\n")

# Append two more records

with open("students.txt", "a") as file:
    file.write("106, Arjun\n")
    file.write("107, Anjali\n")

# Read and display the complete file content

with open("students.txt", "r") as file:
    print("Student Records:\n")
    for line in file:
        print(line.strip())
