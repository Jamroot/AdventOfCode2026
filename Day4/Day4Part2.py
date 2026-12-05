f = open("Input.txt", "r");

input = f.read().replace("\n", "");

#Process each barcode into the minimum pattern with blanks

letters = [];
maxLength = len(input);

#Get the position of every letter in the barcode
for pos, char in enumerate(input):
    if(char == "?"):
        continue;
    letters.append((char, pos));

solution = [];

foundSolution = False;

#For each possible barcode solution length, check if its valid.
for solLen in range(1, maxLength):

    if foundSolution:
        break;

    solution = ["?"] * solLen;

    for letter in letters:        
        
        if not (solution[letter[1] % solLen] == "?" or solution[letter[1] % solLen] == letter[0]): 
            foundSolution = False;
            break;
        
        foundSolution = True;
        solution[letter[1] % solLen] = letter[0];
print(len(solution));



