import sys
sys.setrecursionlimit(10**6);

f = open("Input.txt", "r");

input = f.read().strip().split(" ");

nums = set();

def calculate_buttons(val, button):
    if "bksp" in button:
        out = val//10;
    elif "oct" in button:
        out = int(oct(val)[2:]);
    elif "->" in button:
        out = int(str(val).replace(button[1], button[4]));
    elif "/" in button:
        out = val//int(button[2]);
    elif "*" in button:
        out = val * int(button[2]);
    else:
        out = (val * 10) + int(button[1]);
    return out;

def recurse_buttons(val):
    output = 0;
    if(val > 9999):
        return 0;
    
    for button in input:
        val_to_add = calculate_buttons(val, button);
        if(val_to_add in nums or val_to_add > 9999):
            continue;               
        nums.add(val_to_add);
        output += val_to_add;   
        output += recurse_buttons(val_to_add);  

    return output;

print(recurse_buttons(0));
