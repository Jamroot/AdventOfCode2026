f = open("Input.txt", "r");

input = f.read().strip().split(" ");

button_presses = 3;
star_nums = [0];
curr_nums = [];
val_to_add = None;

output = 0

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

for x in range(button_presses):

    for val in star_nums:

        for button in input:
            
            val_to_add = calculate_buttons(val, button);

            #ensure we dont get duplicates
            if(val_to_add not in curr_nums):
                curr_nums.append(val_to_add);
                val_to_add = None;
                
                #count the numbers up if its the end
                if(x == button_presses - 1):
                    output += curr_nums[-1];

    star_nums = curr_nums;
    curr_nums = [];

print(output);
