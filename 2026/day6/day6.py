from collections import defaultdict

graph_dict = dict()

class Graph:
  def __init__(self):
    self.node_count = 0
    self.nodes = []
    self.adjacent_list = defaultdict(set)
  
  def __str__(self):
    return str(self.__dict__)
  
  def add_vertex(self, node):
    self.adjacent_list[node] = []
    self.nodes.append(node)
    self.node_count += 1
    
  def add_edge(self, node1, node2):
    self.adjacent_list[node1].append(node2)
    self.adjacent_list[node2].append(node1)

  def show_connections(self):
    for node, neighbors in self.adjacent_list.items():
      print(node, end = " --> ")
      print(" ".join(neighbors))


graph = Graph()

with open("testinput.txt", "r", encoding="utf-8") as file:
  for line in file:
    line = line.split("-")
    node = line[0]
    adjacent_nodes = line[1].strip().split(",")
    graph.add_vertex(node)
    for a in adjacent_nodes:
      if a in graph.nodes:
        graph.add_edge(node, a)
      else:
        graph.add_vertex(a)
        graph.add_edge(node, a)
    
    
graph.show_connections()
print(graph.__str__())

def find_possible_centers(graph_dict: Graph):
  possible_centers = list()
  for key, neighbors in graph_dict.adjacent_list.items():
    if len(neighbors) == 4:
      possible_centers.append(key)
  return possible_centers

print(find_possible_centers(graph))


