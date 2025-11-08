"""
Hackathon Project: AI-Powered Learning Companion
------------------------------------------------
Problem:
    Students struggle to understand algorithmic concepts without interactive visual aids.

Challenge:
    Build an educational platform that explains algorithms through interactive games,
    visualizations, and step-by-step walkthroughs.

Impact:
    Makes computer science education more engaging, accessible, and effective.
"""

import time

class AlgorithmVisualizer:
    def bubble_sort(self, arr):
        """Visualize Bubble Sort step by step."""
        n = len(arr)
        for i in range(n):
            for j in range(0, n-i-1):
                if arr[j] > arr[j+1]:
                    arr[j], arr[j+1] = arr[j+1], arr[j]
                print(f"Step {i}-{j}: {arr}")
                time.sleep(0.5)
        return arr

    def insertion_sort(self, arr):
        """Visualize Insertion Sort step by step."""
        for i in range(1, len(arr)):
            key = arr[i]
            j = i - 1
            while j >= 0 and key < arr[j]:
                arr[j + 1] = arr[j]
                j -= 1
                print(f"Inserting {key}: {arr}")
                time.sleep(0.5)
            arr[j + 1] = key
        return arr

if __name__ == "__main__":
    visualizer = AlgorithmVisualizer()
    print("Bubble Sort Demo:")
    visualizer.bubble_sort([5, 3, 8, 4, 2])

    print("\nInsertion Sort Demo:")
    visualizer.insertion_sort([9, 1, 6, 3, 7])
