Set Comprehension

1 - misol

result = {x * x for x in range(1, 21)}
print(result)

2 - misol

words = ["Hello", "WORLD", "PythOn"]
result = {w.lower() for w in words}
print(result)

3 - misol

result = {x for x in range(1, 101) if sum(map(int,str(x))) == 10}
print(result)

4 - misol

text = "Assalomu Aleykum"
result = {ch for ch in text if ch.lower() in "aeiou"}
print(result)

5 - misol
numbers = [5, 10, -15, 20, 7]
result = {x for x in numbers if x > 0 and x % 5 == 0}
print(result)
