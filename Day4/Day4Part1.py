f = open("Input.txt", "r");

input = f.readlines();

#Store our final value
minCodePrints = 0;
#And for fun, the barcode solutions
outputCodes = [];

#Process each barcode into the minimum pattern with blanks

for code in input:

    if(code == "\n"):
        continue;

    letters = [];
    maxLength = len(code);
    
    #Get the position of every letter in the barcode
    for pos, char in enumerate(code.strip()):
        if(char == "?"):
            continue;
        letters.append((char, pos));
    
    #In the case where the code only has one known letter, we know that the simplest barcode is a length of 1 and can ignore it
    if len(letters) == 0:
        minCodePrints += 1;
        continue;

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
    minCodePrints += len(solution);

print(minCodePrints);



