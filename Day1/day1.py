f = open("Input.txt", "r");

count = dict();

#count the instances of each ID in the input data
for line in f:
    #ensure we dont get any junk data
    try:
        line = int(line)
    except:
        continue;
    if line in count:
        count[line] = count[line] + 1;
    else:
        count[line] = float(1);

f.close();


highs = [None] * 3
lows = [None] * 3

#iterate to find the max ID and the min ID 3 times
for x in range(3):
    min_val = float('inf')
    max_val = float('-inf')
    for k, v in count.items():
        if(v < min_val):
            min_val = v;
            lows[x] = k;
        if(v > max_val):
            max_val = v;
            highs[x] = k;
    count.pop(highs[x]);
    count.pop(lows[x]);

print("high: ")
print(highs[0] * highs[1] * highs[2])
print("low: ")
print(lows[0] * lows[1] * lows[2])
