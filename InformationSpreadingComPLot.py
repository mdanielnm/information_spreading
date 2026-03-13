import random
import networkx as nx
import matplotlib.pyplot as plt

def information_spreading(n=20, p_edge=0.2, seed=42):

    # Cria um grafo aleatório de n nós (Erdős–Rényi)
    G = nx.erdos_renyi_graph(n, p_edge)

    # Conjuntos: I = ignorantes, S = spreaders, R = stiflers
    I = set(range(n))
    S = set()
    R = set()

    # Condição inicial
    initial_spreader = random.choice(list(I))
    S.add(initial_spreader)
    I.remove(initial_spreader)

    T = 0  # tempo
    history = []  # para armazenar a evolução
    
    while len(S) > 0:
        new_S = set()
        new_R = set()

        for i in list(S):
            neighbors = list(G.neighbors(i))
            spoke_all = True  # vai verificar se i já falou com todos

            for j in neighbors:
                if j in I:  # só tenta convencer ignorantes
                    p = random.random()
                    dj = G.degree[j]
                    if p <= 1 / dj:
                        new_S.add(j)
                        I.remove(j)
                        spoke_all = False

            # Se i já falou com todos os vizinhos, vira stifler
            if spoke_all:
                new_R.add(i)

        # Atualiza os conjuntos
        S.update(new_S)
        S.difference_update(new_R)
        R.update(new_R)

        # Salva o estado no histórico
        history.append((T, len(I), len(S), len(R)))
        T += 1

    return history


# Exemplo de execução + gráfico
if __name__ == "__main__":
    hist = information_spreading(n=100, p_edge=0.3)

    # Extrai as listas para o gráfico
    tempos = [t for t, _, _, _ in hist]
    ignorantes = [I for _, I, _, _ in hist]
    espalhadores = [S for _, _, S, _ in hist]
    stiflers = [R for _, _, _, R in hist]

    # ---- GRÁFICO ----
    plt.figure(figsize=(8, 5))
    plt.plot(tempos, ignorantes, label="Ignorantes", color="blue")
    plt.plot(tempos, espalhadores, label="Espalhadores", color="orange")
    plt.plot(tempos, stiflers, label="Stiflers", color="green")

    plt.title("Evolução da disseminação de informação")
    plt.xlabel("Tempo (T)")
    plt.ylabel("Número de indivíduos")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()
