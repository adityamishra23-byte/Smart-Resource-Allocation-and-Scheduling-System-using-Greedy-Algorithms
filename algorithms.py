
import heapq


# 1. FRACTIONAL KNAPSACK
def fractional_knapsack(items, capacity):

    items = sorted(
        items,
        key=lambda x: x["profit"] / x["weight"],
        reverse=True
    )

    total_profit = 0
    selected_items = []
    remaining_capacity = capacity

    for item in items:

        if remaining_capacity <= 0:
            break

        if item["weight"] <= remaining_capacity:
            selected_items.append({
                "name": item["name"],
                "weight": item["weight"],
                "fraction": 1,
                "profit": item["profit"]
            })

            total_profit += item["profit"]
            remaining_capacity -= item["weight"]

        else:
            fraction = remaining_capacity / item["weight"]
            profit = item["profit"] * fraction

            selected_items.append({
                "name": item["name"],
                "weight": remaining_capacity,
                "fraction": fraction,
                "profit": profit
            })

            total_profit += profit
            remaining_capacity = 0

    return selected_items, total_profit


# 2. ACTIVITY SELECTION
def activity_selection(activities):

    activities = sorted(
        activities,
        key=lambda x: x["end"]
    )

    selected = []
    last_end = float("-inf")

    for activity in activities:

        if activity["start"] >= last_end:

            selected.append(activity)
            last_end = activity["end"]

    return selected



# 3. HUFFMAN CODING
def huffman_coding(text):

    import heapq
    from itertools import count

    if not text:
        return {}, ""

    frequency = {}

    for char in text:
        frequency[char] = frequency.get(char, 0) + 1

    unique_id = count()
    heap = []

    for char, freq in frequency.items():
        heapq.heappush(
            heap,
            (freq, next(unique_id), char)
        )

    # Special case: Only one unique character
    if len(heap) == 1:
        char = heap[0][2]
        return {char: "0"}, "0" * len(text)

    # Build Huffman Tree
    while len(heap) > 1:

        freq1, _, left = heapq.heappop(heap)
        freq2, _, right = heapq.heappop(heap)

        merged_node = (left, right)

        heapq.heappush(
            heap,
            (freq1 + freq2, next(unique_id), merged_node)
        )

    root = heap[0][2]
    codes = {}

    # Generate Huffman Codes
    def generate_codes(node, code):

        if isinstance(node, str):
            codes[node] = code
            return

        left, right = node

        generate_codes(left, code + "0")
        generate_codes(right, code + "1")

    generate_codes(root, "")

    # Encode Original Text
    encoded_text = "".join(
        codes[char] for char in text
    )

    return codes, encoded_text
