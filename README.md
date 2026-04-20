Smart Transport Network Application

A visual and interactive way to explore transportation systems


📌 About the Project

This project is a desktop-based application built using Python that simulates a transportation network of cities and roads. The main goal was to create something that not only performs graph-based computations but also makes them easy to understand through visualization.

Instead of just calculating shortest paths or minimum spanning trees in the background, this app lets you actually see how these algorithms work — which makes it especially useful for learning and demonstration purposes.


✨ What This App Can Do

Add and remove cities dynamically

Connect cities with weighted roads (distances)

Find shortest paths using Dijkstra’s algorithm

Traverse the network using DFS

Generate a Minimum Spanning Tree using Prim’s algorithm

Visualize the entire network using graphs

Animate how Dijkstra’s algorithm explores nodes step-by-step


🧠 Algorithms Used

This project is built around core graph algorithms:

Dijkstra’s Algorithm → for shortest path calculation

Depth First Search (DFS) → for traversal and reachability

Prim’s Algorithm → for building minimum cost networks


🖥️ Tech Stack

Python

Tkinter → GUI design

NetworkX → graph handling

Matplotlib → visualization and animation


🚀 How to Run the Project

1. Clone the repository
   
git clone https://github.com/your-username/Design-and-Development-of-an-Interactive-Transportation-Network-Application.git

2. Go to the project folder

cd Design-and-Development-of-an-Interactive-Transportation-Network-Application

3. Install required libraries

pip install networkx matplotlib

4. Run the application

python your_file_name.py


🎮 How to Use

Enter a city name and click Add City

Connect two cities using Add Road with a distance

Enter a source city and click Analyze

View:

Shortest paths

DFS traversal order

Reachability

Minimum spanning tree

Click Visualize to see the graph and animations


📊 Visualization Guide

🔵 Blue edges → Shortest paths

🟢 Green edges → Minimum Spanning Tree

🔴 Red nodes (animation) → Visited during Dijkstra

🟡 Yellow node → Starting point



💡 Why I Built This

Understanding graph algorithms can sometimes feel abstract. I wanted to build something that makes these concepts more interactive and visual, so instead of just reading outputs, you can actually see how the network evolves and how decisions are made step-by-step.


🚧 Limitations

Works on locally created data only (no real-time maps)

GUI is basic and can be improved

Not optimized for very large networks


🔮 Future Improvements

Add real-world map integration (like Google Maps API)

Improve UI/UX design

Support saving/loading networks

Add more algorithms (like A*, BFS visualization)


🤝 Contributing

If you have ideas to improve this project, feel free to fork it and submit a pull request.


📄 License

This project is open-source and free to use.
