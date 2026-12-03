def to_pig_latin(x):
    vowels = "aeiouAEIOU"
    
    
    if x[0] in vowels:
        return x + "way"
        
    
    for i, char in enumerate(x):
        if char in vowels:
            return x[i:] + x[:i] + "ay"
            

    return x + "ay"

user_input = input("Enter a x: ")

xs = user_input.split()
result = " ".join([to_pig_latin(w) for w in xs])

print(f"Pig Latin: {result.lower()}")