def print_full_name(first_name, last_name):
    # Write your code here
    op = f"Hello {first_name} {last_name}! you just delved into python"
    
    return op

if __name__ == '__main__':
    first_name = input()
    last_name = input()
    print(print_full_name(first_name, last_name))