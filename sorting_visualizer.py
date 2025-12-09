import tkinter as tk
import random
import time

# ---------------- SETTINGS ----------------
BAR_COLOR = "#4f8df5"
COMPARE_COLOR = "#ff5733"
SWAP_COLOR = "#2ecc71"
SORTED_COLOR = "#b0b3ba"

# ---------------- VISUALIZER CLASS ----------------
class SortingVisualizer:
    def __init__(self, root):
        self.root = root
        self.root.title("Sorting Visualizer (Bubble / Selection / Insertion)")

        # Controls
        frame = tk.Frame(root, bg="#1c1f2a")
        frame.pack(fill="x")

        tk.Button(frame, text="Randomize", command=self.randomize, width=10).pack(side="left", padx=5, pady=5)
        tk.Button(frame, text="Bubble Sort", command=self.bubble_sort, width=10).pack(side="left")
        tk.Button(frame, text="Selection Sort", command=self.selection_sort, width=12).pack(side="left")
        tk.Button(frame, text="Insertion Sort", command=self.insertion_sort, width=12).pack(side="left")

        self.speed_scale = tk.Scale(frame, from_=1, to=200, orient="horizontal", label="Speed (ms)")
        self.speed_scale.set(60)
        self.speed_scale.pack(side="right", padx=10)

        # Canvas
        self.canvas = tk.Canvas(root, width=900, height=400, bg="#0f111a", highlightthickness=0)
        self.canvas.pack()

        self.data = []
        self.randomize()

    # ---------------- HELPER FUNCTIONS ----------------
    def randomize(self):
        self.data = [random.randint(10, 390) for _ in range(70)]
        self.draw()

    def draw(self, highlight_indices=None, colors=None):
        self.canvas.delete("all")
        bar_width = 900 / len(self.data)

        for i, value in enumerate(self.data):
            x1 = i * bar_width
            y1 = 400 - value
            x2 = (i + 1) * bar_width
            y2 = 400

            color = BAR_COLOR
            if highlight_indices and i in highlight_indices:
                color = colors[highlight_indices.index(i)]

            self.canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline="")
        self.root.update()

    def wait(self):
        time.sleep(self.speed_scale.get() / 1000)

    # ---------------- BUBBLE ----------------
    def bubble_sort(self):
        n = len(self.data)
        for i in range(n - 1):
            for j in range(n - 1 - i):
                self.draw([j, j+1], [COMPARE_COLOR, COMPARE_COLOR])
                self.wait()
                if self.data[j] > self.data[j+1]:
                    self.data[j], self.data[j+1] = self.data[j+1], self.data[j]
                    self.draw([j, j+1], [SWAP_COLOR, SWAP_COLOR])
                    self.wait()
        self.highlight_sorted()

    # ---------------- SELECTION ----------------
    def selection_sort(self):
        n = len(self.data)
        for i in range(n):
            min_i = i
            for j in range(i + 1, n):
                self.draw([min_i, j], [COMPARE_COLOR, COMPARE_COLOR])
                self.wait()
                if self.data[j] < self.data[min_i]:
                    min_i = j
            self.data[i], self.data[min_i] = self.data[min_i], self.data[i]
            self.draw([i, min_i], [SWAP_COLOR, SWAP_COLOR])
            self.wait()
        self.highlight_sorted()

    # ---------------- INSERTION ----------------
    def insertion_sort(self):
        for i in range(1, len(self.data)):
            key = self.data[i]
            j = i - 1

            while j >= 0 and self.data[j] > key:
                self.draw([j, j+1], [COMPARE_COLOR, SWAP_COLOR])
                self.wait()
                self.data[j+1] = self.data[j]
                j -= 1

            self.data[j+1] = key
            self.draw([i], [SWAP_COLOR])
            self.wait()

        self.highlight_sorted()

    # ---------------- FINAL ----------------
    def highlight_sorted(self):
        for i in range(len(self.data)):
            self.draw([i], [SORTED_COLOR])
            self.wait()


# ---------------- MAIN ----------------
root = tk.Tk()
app = SortingVisualizer(root)
root.mainloop()
