def isIsomorphic(s, t):
    counts = {}
    for ch in s:
        counts[ch] = counts.get(ch,0) + 1
        
    for ch in t:
        counts[ch] = counts.get(ch,0) + 1
    
    return counts

print(isIsomorphic('egg','add'))





