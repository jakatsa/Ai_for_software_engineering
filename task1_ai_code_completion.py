"""
Week 4 Assignment - Part 2: Practical Implementation
Task 1: AI-Powered Code Completion
Author: [Your Name]
Objective: Compare manual sorting vs. AI-suggested sorting for a list of dictionaries.
"""

# Sample dataset
data = [
    {"name": "Alice", "age": 25, "score": 90},
    {"name": "Bob", "age": 22, "score": 88},
    {"name": "Charlie", "age": 30, "score": 95},
    {"name": "Diana", "age": 28, "score": 92}
]

# ---------------------------------------------------------
# MANUAL IMPLEMENTATION
# ---------------------------------------------------------
def sort_by_key_manual(data, key):
    """
    Sorts a list of dictionaries manually using nested loops (Selection Sort style).
    Time Complexity: O(n^2)
    """
    data = data.copy()  # To avoid mutating the original list
    for i in range(len(data)):
        for j in range(i + 1, len(data)):
            if data[i][key] > data[j][key]:
                data[i], data[j] = data[j], data[i]
    return data


# ---------------------------------------------------------
# AI-SUGGESTED IMPLEMENTATION (GitHub Copilot style)
# ---------------------------------------------------------
def sort_by_key_ai(data, key):
    """
    Sorts a list of dictionaries using Python's built-in sorted() function.
    Time Complexity: O(n log n)
    """
    return sorted(data, key=lambda x: x[key])


# ---------------------------------------------------------
# TESTING BOTH FUNCTIONS
# ---------------------------------------------------------
if __name__ == "__main__":
    print("Original Data:")
    for item in data:
        print(item)

    print("\nManual Sort by 'age':")
    sorted_manual = sort_by_key_manual(data, "age")
    for item in sorted_manual:
        print(item)

    print("\nAI Sort by 'age':")
    sorted_ai = sort_by_key_ai(data, "age")
    for item in sorted_ai:
        print(item)

    print("\nManual Sort by 'score':")
    sorted_manual_score = sort_by_key_manual(data, "score")
    for item in sorted_manual_score:
        print(item)

    print("\nAI Sort by 'score':")
    sorted_ai_score = sort_by_key_ai(data, "score")
    for item in sorted_ai_score:
        print(item)

    # ---------------------------------------------------------
    # SUMMARY
    # ---------------------------------------------------------
    print("\nSummary:")
    print("Manual sort uses nested loops (O(n²)) and is slower for large datasets.")
    print("AI-suggested sort uses sorted() + lambda (O(n log n)), faster and cleaner.")
