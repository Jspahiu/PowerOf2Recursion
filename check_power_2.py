def power_of_two(num):
    if num <= 0:
        return False
    
    if num == 1:
        return True
    
    if num%2 == 0:
        return power_of_two(num/2)
    
    return False


num = 7

if power_of_two(num):
    print(f"This number {num} is a power of two.")
else:
    print(f"This number {num} is not a power of two.")