num = int(input("Enter a number: "))
binary = bin(num)[2:]
max_count = 0
current_count = 0
for bit in binary:
    if bit == '1':
        current_count += 1
        if current_count > max_count:
            max_count = current_count
    else:
        current_count = 0
print("Binary Representation: ", binary)
print("Longest Consecutive 1's: ", max_count)