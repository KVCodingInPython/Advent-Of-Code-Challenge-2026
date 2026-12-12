def create_list(filename):
    matrix = []
    with open(filename, 'r') as file:   
            for line in file:
                line = line.strip()
                if not line:
                     continue
                matrix.append(line)
    return matrix

def create_string(filename):
    s = ""
    with open(filename, 'r') as file:   
            for line in file:
                line = line.strip()
                if not line:
                     continue
                s += line
    return s


string_input = create_string("advent_of_codeday4_input")
string_input.replace("\n", "")

matrix = create_list("advent_of_codeday4_input")
test_matrix = create_list("adventofcodeday4_testinput")


def is_valid(barcode, pattern):
     for i in range(len(barcode)):
          pattern_index = i % len(pattern)

          if barcode[i] != pattern[pattern_index] and barcode[i] != '?':
               return False

     return True


def minimum_instructions(barcode):
     pattern_length = 1
     while pattern_length <= len(barcode):
          pattern = ['r'] * pattern_length
          for i in range(len(barcode)):
               if barcode[i] == '?':
                    continue

               pattern_pos = i % pattern_length
               pattern[pattern_pos] = barcode[i]

          if is_valid(barcode, pattern):
               return pattern_length


          pattern_length += 1

     return 0




def output_minimum_instructions(matrix):
    rows = len(matrix)
    question_mark_count = 0
    for i in range(rows):
         for j in range(len(matrix[i])):
              if matrix[i][j] == '?':
                   question_mark_count += 1

         if question_mark_count == len(matrix[i]): # Base case if all characters in barcode are question marks minimum one instruction
                return 1

    return question_mark_count
              
barcodes = [
    "rgbrgbrgbr",
    "?rv",
    "o??v???y",
    "??bg?v??",
    "??b?????",
    "???"
]

print(minimum_instructions("rgbrgbrgbr"))
print(minimum_instructions("?rv"))
print(minimum_instructions("o??v???y"))
print(minimum_instructions("??bg?v??"))

total = 0

for barcode in matrix:
     result = minimum_instructions(barcode)
     total += result

print(minimum_instructions(string_input))

print("Total:", total)





