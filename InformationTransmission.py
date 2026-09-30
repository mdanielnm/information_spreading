import random
import networkx as nx
import matplotlib.pyplot as plt
import numpy as np

def information_spreading(G, c, a):

    n = G.number_of_nodes()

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
    history.append((T, len(I), len(S), len(R)))

    g_max = max(dict(G.degree()).values())  # grau máximo do grafo
    
    while len(S) > 0:
        new_S = set()
        new_R = set()

        for i in list(S):
            neighbors = list(G.neighbors(i))

            for j in neighbors:
                if j in I:  # só tenta convencer ignorantes
                    p =  np.random.uniform(0, 1)
                    di = G.degree[i]
                    
                    if p <= c/(di**a):
                        new_S.add(j)
                        I.remove(j)
                        #print(f"vértice {i}: passou informação para {j}")
                        

            # i já falou com todos os vizinhos, então vira stifler
            new_R.add(i)


        # Atualiza os conjuntos
        S.update(new_S)
        S.difference_update(new_R)
        R.update(new_R)

        
        # Avança o tempo
        T += 1

        # Salva o estado no histórico
        history.append((T, len(I), len(S), len(R)))

    return history, len(R)


# Exemplo de execução + gráfico
if __name__ == "__main__":

    # Cria um grafo aleatório de n nós (Erdős–Rényi)
    n = 1000
    p_edge = 1.5* np.log(n) / n  # probabilidade de aresta para garantir conectividade
    #G = nx.erdos_renyi_graph(n, p_edge, seed=42)
    G = nx.barabasi_albert_graph(n, 3)
    #G = nx.watts_strogatz_graph(n, 4, 0.1)

    print("Mean network degree:", np.mean([d for _, d in G.degree()]))

    a = 0.2
    c = 0.6

    hist, num_stiflers = information_spreading(G, c, a)

    # Extrai as listas para o gráfico
    tempos = [t for t, _, _, _ in hist]
    ignorantes = [I for _, I, _, _ in hist]
    espalhadores = [S for _, _, S, _ in hist]
    stiflers = [R for _, _, _, R in hist]

    # ---- GRÁFICO ----
    plt.figure(figsize=(6, 5))
    plt.plot(tempos, ignorantes, label="Ignorants", color="blue")
    plt.plot(tempos, espalhadores, label="Spreaders", color="orange")
    plt.plot(tempos, stiflers, label="Stiflers", color="green")

    plt.title(r'$c= 0.6, \alpha = 0.2 \, (R>1)$', fontsize=16)
    plt.xlabel("Time (t)", fontsize=16)
    plt.ylabel("Number of individuals", fontsize=16)
    plt.legend()
    #plt.grid(True)
    plt.tight_layout()
    # Change the font size of the axis tick numbers
    plt.tick_params(axis='both', labelsize=14)
    plt.savefig('BA_info_spread_a02_c06.png', dpi=600, bbox_inches='tight')
    plt.show()

