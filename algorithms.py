from knowledge_base import diseases

# BFS
def bfs(symptoms):
    results = []
    for disease, sym_list in diseases.items():
        if any(sym in sym_list for sym in symptoms):
            results.append(disease)
    return results

# A* (Heuristic Search)
def astar(symptoms):
    best = None
    max_score = -1

    for disease, sym_list in diseases.items():
        score = len(set(symptoms) & set(sym_list))
        if score > max_score:
            max_score = score
            best = disease

    return best, max_score

# Hill Climbing
def hill_climbing(symptoms):
    best = None
    best_score = 0

    for disease, sym_list in diseases.items():
        score = len(set(symptoms) & set(sym_list))
        if score > best_score:
            best_score = score
            best = disease

    return best