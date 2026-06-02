import heapq


def dijkstra(origem, grafo, N):
    distancias = [float('inf')] * (N + 1)
    distancias[origem] = 0
    fila = [(0, origem)]

    while fila:
        custo_atual, u = heapq.heappop(fila)

        if custo_atual > distancias[u]:
            continue

        for vizinho, custo_rua in grafo[u]:
            if distancias[u] + custo_rua < distancias[vizinho]:
                distancias[vizinho] = distancias[u] + custo_rua
                heapq.heappush(fila, (distancias[vizinho], vizinho))

    return distancias


def main():
    # print("Informe o total de casos de teste:")
    total_casos = int(input().strip())

    casos = []

    for i in range(total_casos):
        # print(f"Caso {i + 1}/{total_casos}: informe N M s t p")
        n, m, s, t, p = map(int, input().split())

        arestas = []
        # print(f"Agora informe {m} arestas no formato: u v c")
        for j in range(m):
            u, v, c = map(int, input().split())
            arestas.append((u, v, c))

        casos.append((n, s, t, p, arestas))

    # print("Todos os dados foram inseridos.")

    for n, s, t, p, arestas in casos:
        grafo_direto = [[] for _ in range(n + 1)]
        grafo_reverso = [[] for _ in range(n + 1)]

        for u, v, c in arestas:
            grafo_direto[u].append((v, c))
            grafo_reverso[v].append((u, c))

        dist_desde_s = dijkstra(s, grafo_direto, n)
        dist_ate_t = dijkstra(t, grafo_reverso, n)

        maior_pedagio = -1
        for u, v, c in arestas:
            custo_total = dist_desde_s[u] + c + dist_ate_t[v]
            if custo_total <= p and c > maior_pedagio:
                maior_pedagio = c

        print(maior_pedagio)


if __name__ == '__main__':
    main()
