#1. Count how many times each character appears in a string using a dictionary
s = input("Enter a string: ").strip()
freq = {}
for ch in s:
    freq[ch] = freq.get(ch, 0) + 1
print(freq)

#2. Count how many times each word appears in a sentence using a dictionary
s = input("Enter a sentence: ").strip()
counts = {}
for word in s.split():
    counts[word] = counts.get(word, 0) + 1
print(counts)

#3. Find the most frequent character in a string using a frequency dictionary
s = input("Enter a string: ").strip()
freq = {}
for ch in s:
    freq[ch] = freq.get(ch, 0) + 1

best_ch = ""
best_count = 0
for ch, count in freq.items():
    if count > best_count:
        best_count = count
        best_ch = ch
print(best_ch)

#4. Find the first non-repeating character in a string using a frequency dictionary
s = input("Enter a string: ").strip()
freq = {}
for ch in s:
    freq[ch] = freq.get(ch, 0) + 1

for ch in s:
    if freq[ch] == 1:
        print(ch)
        break
else:
    print("None")

#5. Check whether two strings are anagrams using character count dictionaries
line = input("Enter two strings: ").strip()
parts = line.split()
s1 = parts[0] if len(parts) > 0 else ""
s2 = parts[1] if len(parts) > 1 else ""

d1 = {}
for ch in s1:
    d1[ch] = d1.get(ch, 0) + 1

d2 = {}
for ch in s2:
    d2[ch] = d2.get(ch, 0) + 1

if d1 == d2:
    print("Anagram")
else:
    print("Not Anagram")

#6. Swap keys and values in a dictionary (invert a dictionary)
import ast

raw = input("Enter a dictionary: ").strip()
d = ast.literal_eval(raw)
swapped = {}
for k, v in d.items():
    swapped[v] = k
print(swapped)

#7. Merge two dictionaries into one, keeping the second dictionary's values on duplicate keys
import ast

raw = input("Enter two dictionaries: ").strip()
parts = raw.split("} {")
if len(parts) == 2:
    d1 = ast.literal_eval(parts[0] + "}")
    d2 = ast.literal_eval("{" + parts[1])
else:
    d1 = ast.literal_eval(raw)
    d2 = {}

merged = {}
for k, v in d1.items():
    merged[k] = v
for k, v in d2.items():
    merged[k] = v
print(merged)

#8. Group words by their length using a dictionary
words = input("Enter words: ").split()
grouped = {}
for word in words:
    length = len(word)
    if length not in grouped:
        grouped[length] = []
    grouped[length].append(word)
print(grouped)

#9. Group words by their first letter using a dictionary
words = input("Enter words: ").split()
grouped = {}
for word in words:
    first = word[0]
    if first not in grouped:
        grouped[first] = []
    grouped[first].append(word)
print(grouped)

#10. Find the key with the maximum value in a dictionary
n = int(input("Enter n: ").strip())
scores = {}
for _ in range(n):
    key, val = input().split()
    scores[key] = int(val)

print(scores)
best_key = ""
best_val = None
for k, v in scores.items():
    if best_val is None or v > best_val:
        best_val = v
        best_key = k
print(best_key)

#11. Count how many vowels and consonants are in a string using a dictionary
s = input("Enter a string: ")
vowels_set = "aeiouAEIOU"
result = {"vowels": 0, "consonants": 0}
for ch in s:
    if ch.isalpha():
        if ch in vowels_set:
            result["vowels"] += 1
        else:
            result["consonants"] += 1
print(result)

#12. Map number words to digits using a dictionary and compute their sum
num_words = {
    "zero": 0, "one": 1, "two": 2, "three": 3, "four": 4,
    "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10
}
tokens = input("Enter expression: ").lower().split()
total = 0
for token in tokens:
    if token in num_words:
        total += num_words[token]
print(total)

#13. Store student test scores in a dictionary and print Pass or Fail (60+)
students = {}
while True:
    try:
        line = input().strip()
    except EOFError:
        break
    if not line:
        break
    name, score = line.split()
    students[name] = int(score)

print(students)
for name, score in students.items():
    if score >= 60:
        print(f"{name}: Pass")
    else:
        print(f"{name}: Fail")

#14. Remove all keys from a dictionary whose values are None or empty strings
n = int(input("Enter n: ").strip())
data = {}
for _ in range(n):
    line = input().strip()
    parts = line.split(maxsplit=1)
    key = parts[0]
    if len(parts) == 1 or parts[1] == "" or parts[1].upper() == "NONE":
        val = None if (len(parts) > 1 and parts[1].upper() == "NONE") else ""
    else:
        val = parts[1]
    data[key] = val

print(data)
cleaned = {}
for k, v in data.items():
    if v is not None and v != "":
        cleaned[k] = v
print(cleaned)

#15. Student Records Dictionary (studentID : [name, major, gpa])
n = int(input("Enter n: ").strip())
records = {}
for _ in range(n):
    student_id, name, major, gpa = input().split()
    records[student_id] = [name, major, float(gpa)]

for student_id, info in records.items():
    print(f"{student_id}: {info}")