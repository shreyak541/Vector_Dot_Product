def dot_product(vec1, vec2):
    result = 0
    for i in range(len(vec1)):
        result += vec1[i] * vec2[i]
    return result

print("                Vector Dot Product Calculator               ")
print("------------------------------------------------------------")

n = int(input("\nEnter the number of elements in the vectors: "))

vec1 = []
print("Enter elements of first vector:")
for i in range(n):
    val = int(input(f"Element {i+1}: "))
    vec1.append(val)

vec2 = []
print("Enter elements of second vector:")
for i in range(n):
    val = int(input(f"Element {i+1}: "))
    vec2.append(val)
   
result = dot_product(vec1, vec2)

print(f"\nDot Product of {vec1} and {vec2} = {result}")
