key = {"r":"v", "o":"r", "y":"o", "g":"y", "b":"g", "v":"b"};
navigation = list(input());

def pick_next_char(char):
    if(char in navigation):     
        return char;
    else:
        return pick_next_char(key[char]);

def calculate_longest_path(char):
    navigation.remove(char);
    if(len(navigation) == 0):
        return char;
    return char + calculate_longest_path(pick_next_char(char));

print(calculate_longest_path("r"));


