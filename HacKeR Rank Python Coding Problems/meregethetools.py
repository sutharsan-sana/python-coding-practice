def merge_the_tools(string: str, k: int) -> None:
    for i in range(0, len(string), k):   # jump by k!
        chunk = string[i:i + k]
        seen = []
        for ch in chunk:
            if ch not in seen:
                seen.append(ch)
        print("".join(seen))
            
if __name__ == '__main__':
    string, k = input(), int(input())
    merge_the_tools(string = 'AABCAAADA', k=3)
    
    
    
    
    
    
    
    