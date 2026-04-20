import tkinter as tk
from tkinter import ttk, messagebox
import heapq
import networkx as nx
import matplotlib.pyplot as plt
class TransportNetwork:
    def __init__(self):
        self.graph = {}

    def add_city(self, city):
        if city not in self.graph:
            self.graph[city] = []

    def remove_city(self, city):
        if city in self.graph:
            self.graph.pop(city)
            for c in self.graph:
                self.graph[c] = [(n, w) for n, w in self.graph[c] if n != city]

    def add_road(self, c1, c2, dist):
        self.graph[c1].append((c2, dist))
        self.graph[c2].append((c1, dist))

    def dijkstra(self, start):
        pq = [(0, start)]
        dist = {node: float('inf') for node in self.graph}
        parent = {node: None for node in self.graph}
        dist[start] = 0
        while pq:
            d, node = heapq.heappop(pq)
            for neigh, w in self.graph[node]:
                if dist[neigh] > d + w:
                    dist[neigh] = d + w
                    parent[neigh] = node
                    heapq.heappush(pq, (dist[neigh], neigh))

        return dist, parent

    def get_path(self, parent, target):
        path = []
        while target:
            path.append(target)
            target = parent[target]

        return path[::-1]
    
    def dfs(self, start, visited=None, order=None):
        if visited is None:
         visited = set()
         order = []
        visited.add(start)
        order.append(start)
        for neigh, _ in self.graph[start]:
            if neigh not in visited:
                self.dfs(neigh, visited, order)
        return visited, order

    def prim(self, start):
        visited = set([start])
        pq = []
        for to, w in self.graph[start]:
            heapq.heappush(pq, (w, start, to))
        mst = []
        cost = 0
        while pq:
            w, u, v = heapq.heappop(pq)
            if v not in visited:
                visited.add(v)
                mst.append((u, v, w))
                cost += w
                for nxt, wt in self.graph[v]:
                    if nxt not in visited:
                        heapq.heappush(pq, (wt, v, nxt))

        return mst, cost

class App:
    def __init__(self, root):
        self.net = TransportNetwork()
        self.root = root
        self.root.title("🚦 Smart Transport Network")
        self.root.configure(bg="#1e1e2f")
        self.setup_ui()

    def setup_ui(self):
        style = ttk.Style()
        style.theme_use("default")
        frame = tk.Frame(self.root, bg="#1e1e2f")
        frame.pack(padx=10, pady=10)

        def label(text, r, c):
            tk.Label(frame, text=text, fg="white", bg="#1e1e2f").grid(row=r, column=c)

        def entry(r, c):
            e = tk.Entry(frame, bg="#2d2d44", fg="white", insertbackground="white")
            e.grid(row=r, column=c)
            return e

        def button(text, cmd, r, c, color):
            tk.Button(frame, text=text, command=cmd, bg=color, fg="white", width=12).grid(row=r, column=c, padx=5, pady=5)

        label("City", 0, 0)
        self.city = entry(0, 1)
        button("Add City", self.add_city, 0, 2, "#4CAF50")
        button("Remove City", self.remove_city, 0, 3, "#f44336")
        label("City 1", 1, 0)
        self.c1 = entry(1, 1)
        label("City 2", 1, 2)
        self.c2 = entry(1, 3)
        label("Distance", 2, 0)
        self.dist = entry(2, 1)
        button("Add Road", self.add_road, 2, 2, "#2196F3")
        label("Source", 3, 0)
        self.source = entry(3, 1)
        button("Analyze", self.analyze, 3, 2, "#9C27B0")
        button("Visualize", self.visualize, 3, 3, "#FF9800")
        self.output = tk.Text(frame, height=18, width=75, bg="#111122", fg="#00ffcc")
        self.output.grid(row=4, column=0, columnspan=4, pady=10)

    def add_city(self):
        city = self.city.get()
        self.net.add_city(city)
        messagebox.showinfo("Success", f"{city} added")

    def remove_city(self):
        city = self.city.get()
        self.net.remove_city(city)
        messagebox.showinfo("Removed", f"{city} removed")

    def add_road(self):
        try:
            c1, c2 = self.c1.get(), self.c2.get()
            dist = int(self.dist.get())
            self.net.add_road(c1, c2, dist)
            messagebox.showinfo("Success", "Road added")
        except:
            messagebox.showerror("Error", "Invalid input")

    def analyze(self):
        start = self.source.get()
        dist, parent = self.net.dijkstra(start)
        reachable, order = self.net.dfs(start) 
        mst, cost = self.net.prim(start)
        self.output.delete(1.0, tk.END)
        self.output.insert(tk.END, "📍 SHORTEST PATHS\n")
        for city in dist:
            path = self.net.get_path(parent, city)
            self.output.insert(tk.END, f"{city}: {path} | Cost={dist[city]}\n")

        self.output.insert(tk.END, "\n🔁 TRAVERSAL ORDER (DFS)\n")
        self.output.insert(tk.END, " -> ".join(order) + "\n")
        self.output.insert(tk.END, "\n🌐 REACHABILITY\n")
        for city in self.net.graph:
            status = "✔" if city in reachable else "❌"
            self.output.insert(tk.END, f"{city}: {status}\n")
        self.output.insert(tk.END, "\n MINIMUM COST NETWORK (MST)\n")
        for u, v, w in mst:
            self.output.insert(tk.END, f"{u}-{v} ({w})\n")
        self.output.insert(tk.END, f"\nTotal Cost: {cost}\n")
        self.last_parent = parent
        self.last_mst = mst
        self.last_start = start

    def animate_dijkstra(self, G, pos, start):
        visited = set()
        pq = [(0, start)]
        dist = {node: float('inf') for node in self.net.graph}
        dist[start] = 0
        while pq:
            d, node = heapq.heappop(pq)
            if node in visited:
                continue
            visited.add(node)
            plt.clf()
            node_colors = []
            for n in G.nodes():
                if n == start:
                    node_colors.append("yellow")
                elif n in visited:
                    node_colors.append("red")
                else:
                    node_colors.append("skyblue")
            nx.draw(G, pos,
                    with_labels=True,
                    node_color=node_colors,
                    node_size=800,
                    edge_color="gray")

            nx.draw_networkx_edge_labels(G, pos,edge_labels=nx.get_edge_attributes(G, 'weight'))
            plt.title(f"Visiting: {node}")
            plt.pause(0.8)
            for neigh, w in self.net.graph[node]:
                if dist[neigh] > d + w:
                    dist[neigh] = d + w
                    heapq.heappush(pq, (dist[neigh], neigh))
    def visualize(self):
        G = nx.Graph()
        for u in self.net.graph:
            for v, w in self.net.graph[u]:
                G.add_edge(u, v, weight=w)
        pos = nx.spring_layout(G)
        plt.figure(figsize=(8, 6))
        try:
            self.animate_dijkstra(G, pos, self.last_start)
        except:
            pass

        plt.clf()
        labels = nx.get_edge_attributes(G, 'weight')
        mst_edges = [(u, v) for u, v, _ in self.last_mst]
        sp_edges = []
        for city in self.net.graph:
            path = self.net.get_path(self.last_parent, city)
            for i in range(len(path) - 1):
                sp_edges.append((path[i], path[i + 1]))

        edge_colors = []
        for edge in G.edges():
            if edge in mst_edges or edge[::-1] in mst_edges:
                edge_colors.append("green")
            elif edge in sp_edges or edge[::-1] in sp_edges:
                edge_colors.append("blue")
            else:
                edge_colors.append("gray")
        nx.draw(G, pos,
                with_labels=True,
                node_color="skyblue",
                node_size=800,
                edge_color=edge_colors)
        nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)
        plt.title("🔵 Shortest Path | 🟢 MST | 🔴 Animated Traversal")
        plt.show()
root = tk.Tk()
app = App(root)
root.mainloop()