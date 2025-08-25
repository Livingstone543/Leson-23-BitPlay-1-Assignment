def rightmost_set_bit(n):
    if n == 0:
        return -1  
    
  
    isolated_bit = n & -n  
    
    position = (isolated_bit.bit_length() - 1)
    
    return position

num = int(input("Enter a number: "))
pos = rightmost_set_bit(num)

if pos == -1:
    print("No set bit found (number is 0).")
else:
    print(f"The rightmost set bit of {num} is at position {pos}.")