
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from algorithms import (
    fractional_knapsack,
    activity_selection,
    huffman_coding
)

from performance import measure_performance


def draw_huffman_tree(codes):

    if not codes:
        return

    root = {}

    # Build tree from Huffman codes
    for char, code in codes.items():
        node = root

        for bit in code:
            if bit not in node:
                node[bit] = {}

            node = node[bit]

        node["char"] = repr(char)

    positions = {}
    edges = []
    leaf_count = [0]

    def calculate_positions(node, depth=0, path=""):

        if "char" in node:
            x = leaf_count[0]
            leaf_count[0] += 1
            positions[path] = (x, -depth, node["char"])
            return x

        child_positions = []

        for bit in ["0", "1"]:
            if bit in node:
                child_x = calculate_positions(
                    node[bit], depth + 1, path + bit
                )
                child_positions.append((bit, child_x))

        x = sum(p[1] for p in child_positions) / len(child_positions)
        positions[path] = (x, -depth, "Root" if depth == 0 else "")

        for bit, child_x in child_positions:
            edges.append((x, -depth, child_x, -(depth + 1), bit))

        return x

    calculate_positions(root)

    fig, ax = plt.subplots(figsize=(12, 6))

    for x1, y1, x2, y2, bit in edges:
        ax.plot([x1, x2], [y1, y2], linewidth=1.5)
        ax.text((x1+x2)/2, (y1+y2)/2, bit, fontsize=11)

    for x, y, label in positions.values():
        ax.scatter(x, y, s=900)
        ax.text(x, y, label, ha="center", va="center", fontsize=9)

    ax.set_title("Huffman Coding Binary Tree")
    ax.axis("off")
    plt.tight_layout()

    fig.savefig("graphs/huffman_tree.png", dpi=300, bbox_inches="tight")

    st.pyplot(fig)
    plt.close(fig)



# PAGE CONFIGURATION
st.set_page_config(
    page_title="Smart Resource Allocation System",
    page_icon="⚙️",
    layout="wide"
)


# TITLE
st.title("Smart Resource Allocation and Scheduling System")
st.write(
    "A Greedy Algorithm Based Optimization Application"
)

st.divider()


# SIDEBAR
st.sidebar.title("Navigation")

menu = st.sidebar.radio(
    "Select Algorithm",
    [
        "Home",
        "Fractional Knapsack",
        "Activity Selection",
        "Huffman Coding",
        "Performance Analysis"
    ]
)


# STORE PERFORMANCE RESULTS
if "performance_data" not in st.session_state:
    st.session_state.performance_data = []


# HOME PAGE
if menu == "Home":

    st.header("Project Dashboard")

    col1, col2, col3 = st.columns(3)

    col1.metric("Algorithms", "3")
    col2.metric("Approach", "Greedy")
    col3.metric("Application", "Optimization")

    st.subheader("Available Algorithms")

    st.markdown("""
    1. **Fractional Knapsack:** Resource allocation
    2. **Activity Selection:** Task scheduling
    3. **Huffman Coding:** Data compression
    """)

    st.info(
        "Select an algorithm from the sidebar to get started."
    )


# FRACTIONAL KNAPSACK
elif menu == "Fractional Knapsack":

    st.header("Fractional Knapsack")
    st.write("Select resources within a limited capacity.")

    capacity = st.number_input(
        "Enter Knapsack Capacity",
        min_value=1,
        value=50
    )

    number = st.number_input(
        "Number of Items",
        min_value=1,
        max_value=20,
        value=3
    )

    items = []

    for i in range(int(number)):

        st.subheader(f"Item {i + 1}")

        c1, c2, c3 = st.columns(3)

        name = c1.text_input(
            "Item Name",
            value=f"Item {i + 1}",
            key=f"kn_name_{i}"
        )

        weight = c2.number_input(
            "Weight",
            min_value=0.1,
            value=float((i + 1) * 10),
            key=f"kn_weight_{i}"
        )

        profit = c3.number_input(
            "Profit",
            min_value=0.0,
            value=float((i + 1) * 100),
            key=f"kn_profit_{i}"
        )

        items.append({
            "name": name,
            "weight": weight,
            "profit": profit
        })

    if st.button("Calculate Maximum Profit"):

        result = measure_performance(
            fractional_knapsack,
            items,
            capacity
        )

        selected, total_profit = result["result"]

        st.success(f"Maximum Profit: {total_profit:.2f}")

        if selected:

            st.subheader("Selected Resources")
            st.dataframe(pd.DataFrame(selected))

        st.write(
            f"Execution Time: {result['execution_time']:.6f} ms"
        )

        st.write(
            f"Memory Used: {result['memory_used']:.4f} KB"
        )

        st.session_state.performance_data.append({
            "Algorithm": "Fractional Knapsack",
            "Execution Time (ms)": result["execution_time"],
            "Memory (KB)": result["memory_used"]
        })


# ACTIVITY SELECTION
elif menu == "Activity Selection":

    st.header("Activity Selection")
    st.write("Select maximum non-overlapping activities.")

    number = st.number_input(
        "Number of Activities",
        min_value=1,
        max_value=20,
        value=4
    )

    activities = []

    for i in range(int(number)):

        st.subheader(f"Activity {i + 1}")

        c1, c2 = st.columns(2)

        start = c1.number_input(
            "Start Time",
            min_value=0,
            value=i * 2,
            key=f"start_{i}"
        )

        end = c2.number_input(
            "End Time",
            min_value=1,
            value=i * 2 + 1,
            key=f"end_{i}"
        )

        activities.append({
            "name": f"Activity {i + 1}",
            "start": start,
            "end": end
        })

    if st.button("Schedule Activities"):

        if any(a["end"] <= a["start"] for a in activities):
            st.error("End time must be greater than start time.")

        else:

            result = measure_performance(
                activity_selection,
                activities
            )

            selected = result["result"]

            st.success(
                f"Total Selected Activities: {len(selected)}"
            )

            st.dataframe(pd.DataFrame(selected))

            st.write(
                f"Execution Time: {result['execution_time']:.6f} ms"
            )

            st.write(
                f"Memory Used: {result['memory_used']:.4f} KB"
            )

            st.session_state.performance_data.append({
                "Algorithm": "Activity Selection",
                "Execution Time (ms)": result["execution_time"],
                "Memory (KB)": result["memory_used"]
            })


# HUFFMAN CODING
elif menu == "Huffman Coding":

    st.header("Huffman Coding")
    st.write("Compress text using Huffman Encoding.")

    text = st.text_area(
        "Enter Text",
        value="HELLO WORLD"
    )

    if st.button("Generate Huffman Codes"):

        if text:

            result = measure_performance(
                huffman_coding,
                text
            )

            codes, encoded = result["result"]
            st.subheader("Huffman Binary Tree Visualization")
            draw_huffman_tree(codes)

            st.subheader("Character Codes")

            code_data = [
                {
                    "Character": repr(char),
                    "Frequency": text.count(char),
                    "Huffman Code": code
                }
                for char, code in codes.items()
            ]

            st.dataframe(pd.DataFrame(code_data))

            st.subheader("Encoded Data")
            st.code(encoded)

            original_bits = len(text) * 8
            compressed_bits = len(encoded)

            st.metric(
                "Original Size",
                f"{original_bits} bits"
            )

            st.metric(
                "Encoded Size",
                f"{compressed_bits} bits"
            )

            if original_bits > 0:

                saving = (
                    (original_bits - compressed_bits)
                    / original_bits
                ) * 100

                st.metric(
                    "Size Reduction",
                    f"{saving:.2f}%"
                )

            st.write(
                f"Execution Time: {result['execution_time']:.6f} ms"
            )

            st.write(
                f"Memory Used: {result['memory_used']:.4f} KB"
            )

            st.session_state.performance_data.append({
                "Algorithm": "Huffman Coding",
                "Execution Time (ms)": result["execution_time"],
                "Memory (KB)": result["memory_used"]
            })

        else:
            st.warning("Please enter some text.")


# PERFORMANCE ANALYSIS
elif menu == "Performance Analysis":

    st.header("Performance Analysis")

    if st.session_state.performance_data:

        df = pd.DataFrame(
            st.session_state.performance_data
        )

        st.subheader("Performance Results")
        st.dataframe(df, use_container_width=True)

        
        st.subheader("Execution Time Comparison")

        fig1, ax1 = plt.subplots()

        ax1.bar(
            df["Algorithm"],
            df["Execution Time (ms)"]
        )

        ax1.set_ylabel("Time (ms)")
        ax1.set_xlabel("Algorithm")
        ax1.set_title("Execution Time Comparison")

        plt.xticks(rotation=15)
        plt.tight_layout()

        fig1.savefig(
            "graphs/execution_time_comparison.png",
            dpi=300,
            bbox_inches="tight"
        )

        st.pyplot(fig1)
        plt.close(fig1)

        st.subheader("Memory Usage Comparison")

        fig2, ax2 = plt.subplots()

        ax2.bar(
            df["Algorithm"],
            df["Memory (KB)"]
        )

        ax2.set_ylabel("Memory (KB)")
        ax2.set_xlabel("Algorithm")
        ax2.set_title("Memory Usage Comparison")

        plt.xticks(rotation=15)
        plt.tight_layout()

        fig2.savefig(
            "graphs/memory_usage_comparison.png",
            dpi=300,
            bbox_inches="tight"
        )

        st.pyplot(fig2)
        plt.close(fig2)

        st.subheader("Algorithm Complexity Comparison")

        complexity_data = {
            "Algorithm": [
                "Fractional Knapsack",
                "Activity Selection",
                "Huffman Coding"
            ],
            "Time Complexity": [
                "O(n log n)",
                "O(n log n)",
                "O(L + k log k)"
            ],
            "Space Complexity": [
                "O(n)",
                "O(n)",
                "O(k + L)"
            ],
            "Approach": [
                "Profit / Weight Ratio",
                "Earliest Finish Time",
                "Minimum Frequency"
            ]
        }

        complexity_df = pd.DataFrame(complexity_data)

        st.dataframe(
            complexity_df,
            use_container_width=True,
            hide_index=True
        )
        
        st.subheader("Results and Observations")

        st.markdown("""
        ### 1. Fractional Knapsack
        - Selects items based on profit-to-weight ratio.
        - Maximizes profit within the given capacity.
        - Uses a Greedy approach.

        ### 2. Activity Selection
        - Selects the maximum number of non-overlapping activities.
        - Gives priority to activities with earlier finishing times.
        - Uses a Greedy approach.

        ### 3. Huffman Coding
        - Generates binary codes for characters.
        - Frequently occurring characters get shorter codes.
        - Helps reduce encoded data size.

        ### Overall Observation
        - All three algorithms use the Greedy technique.
        - Execution time and memory usage depend on input size.
        - Graphs help compare algorithm performance.
        """)

    else:

        st.info(
            "Run at least one algorithm to see performance results."
        )


st.divider()

st.caption(
    "DAA Lab 3 | Smart Resource Allocation and Scheduling System"
)


