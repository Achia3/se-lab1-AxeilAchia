def average(grades):
    if not grades:
        return 0
    return sum(grades) / len(grades)


# Example usage
scores = [88, 92, 79, 95]
print(average(scores))  # Output: 88.5python -m pytest