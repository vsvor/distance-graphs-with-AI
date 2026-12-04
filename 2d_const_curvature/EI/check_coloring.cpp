// Exhaustive four-coloring search using forward checking with singleton propagation.
// The first triangle is pinned to colors 1, 2 and 3 by color-permutation symmetry.
#include <algorithm>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

struct Change {
    int vertex;
    unsigned old_mask;
};

class ColorSearch {
public:
    explicit ColorSearch(std::vector<std::vector<int>> edges)
        : neighbors(std::move(edges)), allowed(neighbors.size(), 15u) {}

    bool solve() {
        if (neighbors.size() >= 3 && adjacent(0, 1) && adjacent(0, 2) && adjacent(1, 2)) {
            for (int vertex = 0; vertex < 3; vertex++) {
                if (!assign(vertex, 1u << vertex)) return false;
            }
        }
        return search();
    }

    void print_solution() const {
        for (const auto& mask : allowed) std::cout << __builtin_ctz(mask) + 1;
        std::cout << '\n';
    }

    std::uint64_t nodes = 0;

private:
    std::vector<std::vector<int>> neighbors;
    std::vector<unsigned> allowed;
    std::vector<Change> changes;

    bool adjacent(int i, int j) const {
        return std::find(neighbors[i].begin(), neighbors[i].end(), j) != neighbors[i].end();
    }

    void update(int v, unsigned mask) {
        changes.push_back({v, allowed[v]});
        allowed[v] = mask;
    }

    void undo(std::size_t old_size) {
        while (changes.size() > old_size) {
            const auto c = changes.back();
            allowed[c.vertex] = c.old_mask;
            changes.pop_back();
        }
    }

    bool assign(int vertex, unsigned bit) {
        if (!(allowed[vertex] & bit)) return false;
        update(vertex, bit);
        std::vector<int> todo = {vertex};
        while (!todo.empty()) {
            int v = todo.back();
            todo.pop_back();
            for (int w : neighbors[v]) {
                unsigned reduced = allowed[w] & ~allowed[v];
                if (reduced == 0) return false;
                if (reduced == allowed[w]) continue;
                update(w, reduced);
                if ((reduced & (reduced - 1u)) == 0) todo.push_back(w);
            }
        }
        return true;
    }

    bool search() {
        nodes++;
        int v = 0;
        while (v < static_cast<int>(allowed.size()) && (allowed[v] & (allowed[v]-1u)) == 0) v++;
        if (v == static_cast<int>(allowed.size())) {
            for (int w = 0; w < v; w++)
                for (int u : neighbors[w])
                    if (allowed[w] == allowed[u]) throw std::logic_error("invalid coloring");
            return true;
        }
        auto save = changes.size();
        for (unsigned choices = allowed[v]; choices; choices &= choices-1u) {
            unsigned bit = choices & -choices;
            if (assign(v, bit) && search()) return true;
            undo(save);
        }
        return false;
    }
};

int main(int argc, char** argv) {
    if (argc != 2) {
        std::cerr << "usage: check_coloring EDGEFILE\n";
        return 2;
    }
    std::ifstream in(argv[1]);
    int n, m;
    if (!(in >> n >> m) || n < 1 || m < 0) return 2;
    std::vector<std::vector<int>> adj(n);
    for (int i = 0; i < m; i++) {
        int v, w;
        if (!(in >> v >> w) || w <= v || v < 1 || w > n) return 2;
        adj[v-1].push_back(w-1);
        adj[w-1].push_back(v-1);
    }
    ColorSearch solver(std::move(adj));
    bool has_coloring = solver.solve();
    std::cout << (has_coloring ? "Four-colorable" : "No four-coloring")
              << " (" << n << " vertices, " << m << " edges, "
              << solver.nodes << " search nodes).\n";
    if (has_coloring) solver.print_solution();
}
