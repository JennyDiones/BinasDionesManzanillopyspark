# numbers 1 to 20 → distributed across the cluster
numbers = spark.sparkContext.parallelize(range(1, 21))

print("Original numbers:", numbers.collect())

# Keep only even numbers
even_numbers = numbers.filter(lambda x: x % 2 == 0)

# Double each remaining number
doubled = even_numbers.map(lambda x: x * 2)

# Square each value
squared = doubled.map(lambda x: x ** 2)

# Add 10 to each result
shifted = squared.map(lambda x: x + 10)

# Keep only values > 50
filtered_large = shifted.filter(lambda x: x > 50)

# Optional: sort descending (just for nicer output)
sorted_desc = filtered_large.sortBy(lambda x: x, ascending=False)

# Show final result
print("\nFinal result (sorted descending):")
print(sorted_desc.collect())

# Count how many numbers survived all filters
print("\nCount of remaining numbers:", filtered_large.count())