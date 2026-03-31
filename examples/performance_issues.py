"""Example 3: Code with performance inefficiencies."""


# PERFORMANCE BUG 1: Inefficient list operations
def find_duplicates_slow(items):
    # O(n²) algorithm - terrible for large lists
    duplicates = []
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            if items[i] == items[j] and items[i] not in duplicates:
                duplicates.append(items[i])
    return duplicates


# PERFORMANCE BUG 2: String concatenation in loop
def build_string_slow(words):
    # String concatenation creates new string object each iteration
    result = ""
    for word in words:
        result = result + word + " "  # O(n) operation repeated n times = O(n²)
    return result


# PERFORMANCE BUG 3: Redundant database queries
def get_user_orders_slow(user_id):
    orders = []
    # This makes 1 + n queries! (1 for users, n for each order)
    user = get_user_by_id(user_id)  # Query 1
    for order_id in user['order_ids']:
        order = get_order_by_id(order_id)  # Query N
        orders.append(order)
    return orders


# PERFORMANCE BUG 4: Inefficient sorting in nested loop
def sort_all_arrays(array_of_arrays):
    results = []
    for arr in array_of_arrays:
        # Sorts on every iteration instead of once at end
        arr.sort()  # Repeated sorting
        results.append(arr)
    return results


# PERFORMANCE BUG 5: Unnecessary deep copies
def process_nested_structure(data):
    import copy
    # Deep copy entire structure when only modifying small part
    data_copy = copy.deepcopy(data)  # Very expensive for large structures
    data_copy['single_field'] = "new_value"
    return data_copy


# PERFORMANCE BUG 6: List comprehension inefficiency
def filter_and_sort_inefficient(items):
    # Filtering after sorting - should sort filtered data
    sorted_items = sorted(items)  # Sort everything
    filtered = [x for x in sorted_items if x > 100]  # Then filter
    return filtered
