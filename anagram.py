

pattern = "abba"
s = "dog cat cat fish"

# split_s  = set(s.split())
# split_pattern = set(pattern)
words = s.split()
# split_s = [word for word in words] #set(s.split())
# split_pattern = [char for char in pattern]
# split_s_dict = {char: s.split(" ").count(char) for char in s.split(" ") } #set(s.split())
# split_pattern_dict = {char: pattern.count(char) for char in pattern}#set(pattern)
# print(split_s)
# print(split_pattern)
# print("-----------")
# print(split_s_dict)
# print(split_pattern_dict)
letter_to_word = {}
for char_word, char_pattern in zip(words, pattern):
        if char_pattern not in letter_to_word.values():
            letter_to_word[char_pattern] = letter_to_word.get(char_pattern, "") + char_word
        else:

            pass




print(letter_to_word)