def concatenate(s1: str, s2: str) -> str:
    pass
    x= s1 + s2
    y= len(x)
    
    if y>10:
        return ("Too long!")
    else:
        return x




# do not modify below this line
print(concatenate("He", "llo"))
print(concatenate("Hello ", "world!"))
print(concatenate("Length", "of10"))
