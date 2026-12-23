"""Benchmarks for Panther similarity and random walk sampling."""

import networkx as nx


class PantherBenchmarks:
    params = ("BA(500)", "BA(2000)", "BA(2000)+isolate", "complete(75)")
    param_names = ("graph",)

    def setup(self, graph):
        if graph == "complete(75)":
            self.G = nx.complete_graph(75)
        else:
            n = 500 if graph == "BA(500)" else 2000
            self.G = nx.barabasi_albert_graph(n, 2, seed=42)
            if graph == "BA(2000)+isolate":
                self.G.add_node("isolate")
        self.sample_size = 3 * self.G.number_of_edges()

    def time_generate_random_paths(self, graph):
        for _ in nx.generate_random_paths(self.G, self.sample_size, seed=42):
            pass

    def time_generate_random_paths_with_source(self, graph):
        for _ in nx.generate_random_paths(self.G, 10, source=0, seed=42):
            pass

    def time_panther_similarity(self, graph):
        nx.panther_similarity(self.G, 0, seed=42)

    def time_panther_vector_similarity(self, graph):
        nx.panther_vector_similarity(self.G, 0, seed=42)

    peakmem_generate_random_paths = time_generate_random_paths
    peakmem_panther_similarity = time_panther_similarity
    peakmem_panther_vector_similarity = time_panther_vector_similarity
