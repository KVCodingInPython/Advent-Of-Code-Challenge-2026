from collections import deque


# [0->4] [/2] [oct] [8] [*7] [1->9] [*6] [bksp] [9]
buttons = ["0->4", "/2", "oct", "8", "*7", "1->9", "*6", "bksp", "9"]

def button_operations(button, num):
    num_str = str(num)

    if len(button) == 1:
        if num == 0:
            return int(button)
        
        return int(num_str + button)

    elif button[0] == "*":
        num = num * int(button[1:])
        return num

    elif button[0] == "/":
        res = int(num) // int(button[1:])
        return res

    
    elif button == "bksp":
        if len(num_str) == 1:
            return 0

        return int(num_str[:-1])


    elif "->" in button:
        new_str = ""
        for i in range(len(num_str)):
            if num_str[i] == button[0]:
                new_str += button[3]

            else:
                new_str += num_str[i]

        return int(new_str)

    
    elif button == "oct":
        octal_form = oct(int(num))
        octal_str = str(octal_form)
        octal_num = int(octal_str[2:])
        return int(octal_num)

    else:
        raise NameError("Incorrect operation entered, check the list at the top of the code for all possible valid operations")

    
    



   # Parse the buttons so [0 - > 4] change all '0's to '4'
    # [/2] -> divide num by 2
    # [oct] -> convert decimal num to oct -> 'oct(num)'
    # [8] / [9] -> Append a number (8 or 9) to your current number (If num is 0 add an 8 or 9 to it)
    # [*7] -> multiply number by 7
    # [1->9] -> All instances of 1 changed to 9
    # [*6] -> Multiply num by 6
    # [bksp] -> remove rightmost digit of num (convert num to string, remove (len - 1) character and convert back to int using int())
def most_three_buttons(buttons):
    queue = deque()
    reachable = set()
    # Do a BFS search
    # The first operation must always be [9] or [8] or [n], where n is any positive integer
    queue.append((0, 0))
    reachable.add(0)

    '''first_buttons = ["8", "9", "0->4"]
    for button in first_buttons:
        result = button_operations(button, 0)

        queue.append((result, 1))
        reachable.add(result)
    '''
    

    while queue:
        num, presses = queue.popleft()
      

        for button in buttons:
            result = button_operations(button, num)
            if result > 9999:
                result = num

            if result not in reachable:
                reachable.add(result)
                queue.append((result, presses + 1))

    total_sum = 0
    for num in reachable:
        total_sum += int(num)

    return total_sum


test_buttons = ["9", "*9", "/2", "1->9", "oct", "bksp"]

print(most_three_buttons(buttons))













 




