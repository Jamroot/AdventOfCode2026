key = {"r":1, "o":2, "y":3, "g":4, "b":5, "v":6};
navigation = input();
previous_char = "r";
distance = 0;

for char in navigation:
    if(key[char] < key[previous_char]):
        distance += key[char];
        distance += 6 - key[previous_char];
    elif(key[char] > key[previous_char]):
        distance += key[char] - key[previous_char];
    elif(key[char] == key[previous_char]):
        distance += 6;
    previous_char = char;

print(distance);
