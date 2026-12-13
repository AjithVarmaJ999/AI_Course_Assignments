import networkx as nx
import matplotlib.pyplot as plt


# District names and approximate boundary-neighbour relationships.
districts = [
    "Adilabad", "Bhadradri Kothagudem", "Hanamkonda", "Hyderabad",
    "Jagtial", "Jangaon", "Jayashankar Bhupalpally", "Jogulamba Gadwal",
    "Kamareddy", "Karimnagar", "Khammam", "Kumuram Bheem Asifabad",
    "Mahabubabad", "Mahabubnagar", "Mancherial", "Medak", "Medchal-Malkajgiri",
    "Mulugu", "Nagarkurnool", "Nalgonda", "Narayanpet", "Nirmal",
    "Nizamabad", "Peddapalli", "Rajanna Sircilla", "Rangareddy",
    "Sangareddy", "Siddipet", "Suryapet", "Vikarabad", "Wanaparthy",
    "Warangal", "Yadadri Bhuvanagiri"
]

# Each pair represents two districts that share a boundary.
edges = [
    ("Adilabad","Nirmal"), ("Adilabad","Kumuram Bheem Asifabad"),
    ("Kumuram Bheem Asifabad","Mancherial"), ("Kumuram Bheem Asifabad","Nirmal"),
    ("Mancherial","Nirmal"), ("Mancherial","Jagtial"), ("Mancherial","Peddapalli"),
    ("Nirmal","Nizamabad"), ("Nirmal","Jagtial"), ("Nizamabad","Kamareddy"),
    ("Nizamabad","Jagtial"), ("Kamareddy","Medak"), ("Kamareddy","Siddipet"),
    ("Kamareddy","Rajanna Sircilla"), ("Jagtial","Rajanna Sircilla"),
    ("Jagtial","Karimnagar"), ("Jagtial","Peddapalli"),
    ("Rajanna Sircilla","Karimnagar"), ("Rajanna Sircilla","Siddipet"),
    ("Karimnagar","Peddapalli"), ("Karimnagar","Siddipet"),
    ("Peddapalli","Jayashankar Bhupalpally"), ("Peddapalli","Hanamkonda"),
    ("Siddipet","Medak"), ("Siddipet","Medchal-Malkajgiri"),
    ("Siddipet","Yadadri Bhuvanagiri"), ("Siddipet","Jangaon"),
    ("Medak","Sangareddy"), ("Medak","Medchal-Malkajgiri"),
    ("Sangareddy","Medchal-Malkajgiri"), ("Sangareddy","Vikarabad"),
    ("Sangareddy","Rangareddy"), ("Medchal-Malkajgiri","Hyderabad"),
    ("Medchal-Malkajgiri","Rangareddy"), ("Hyderabad","Rangareddy"),
    ("Rangareddy","Vikarabad"), ("Rangareddy","Mahabubnagar"),
    ("Rangareddy","Yadadri Bhuvanagiri"), ("Vikarabad","Mahabubnagar"),
    ("Vikarabad","Narayanpet"), ("Mahabubnagar","Narayanpet"),
    ("Mahabubnagar","Wanaparthy"), ("Mahabubnagar","Nagarkurnool"),
    ("Narayanpet","Wanaparthy"), ("Wanaparthy","Nagarkurnool"),
    ("Nagarkurnool","Nalgonda"), ("Nagarkurnool","Nalgonda"),
    ("Nalgonda","Yadadri Bhuvanagiri"), ("Nalgonda","Suryapet"),
    ("Yadadri Bhuvanagiri","Jangaon"), ("Yadadri Bhuvanagiri","Suryapet"),
    ("Suryapet","Khammam"), ("Suryapet","Mahabubabad"),
    ("Khammam","Bhadradri Kothagudem"), ("Khammam","Mahabubabad"),
    ("Bhadradri Kothagudem","Mulugu"), ("Bhadradri Kothagudem","Jayashankar Bhupalpally"),
    ("Mulugu","Jayashankar Bhupalpally"), ("Mulugu","Hanamkonda"),
    ("Jayashankar Bhupalpally","Hanamkonda"), ("Jayashankar Bhupalpally","Mancherial"),
    ("Hanamkonda","Warangal"), ("Hanamkonda","Jangaon"),
    ("Warangal","Jangaon"), ("Warangal","Mahabubabad"),
    ("Jangaon","Mahabubabad"), ("Mahabubabad","Khammam")
]



# Available colors
colors = ["Red", "Green", "Blue", "Yellow"]

# Create domains for all districts
domains = {}

for district in districts:
    domains[district] = colors.copy()


# AC-3 Algorithm
def ac3():

    for first, second in edges:

        for color in domains[first][:]:

            if domains[second] == [color]:
                domains[first].remove(color)

        for color in domains[second][:]:

            if domains[first] == [color]:
                domains[second].remove(color)

    return True


# Graph Coloring using Backtracking
def coloring(assignment):

    if len(assignment) == len(districts):
        return True

    for district in districts:

        if district not in assignment:

            for color in domains[district]:

                safe = True

                for first, second in edges:

                    if first == district and assignment.get(second) == color:
                        safe = False

                    if second == district and assignment.get(first) == color:
                        safe = False

                if safe:

                    assignment[district] = color

                    if coloring(assignment):
                        return True

                    del assignment[district]

            return False

    return False


print("Total Districts:", len(districts))

# Apply AC-3
ac3()

print("AC-3 completed successfully.")

# Apply Graph Coloring
assignment = {}

if coloring(assignment):

    print("\nDistrict Color Assignment:")

    for district in districts:
        print(district, ":", assignment[district])

    # Display graph
    G = nx.Graph()
    G.add_nodes_from(districts)
    G.add_edges_from(edges)

    node_colors = []

    for district in districts:
        node_colors.append(assignment[district])

    plt.figure(figsize=(16, 12))

    position = nx.spring_layout(G, seed=42)

    nx.draw(
        G,
        position,
        with_labels=True,
        node_color=node_colors,
        node_size=1800,
        font_size=7
    )

    plt.title("Telangana District Graph Coloring")

    plt.savefig("telangana_coloring.png")

    plt.show()

    print("\nGraph saved successfully!")

else:
    print("No valid coloring found!")

