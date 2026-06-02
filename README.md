# UVA 12047 - Highest Paid Toll

Este repositório contém a resolução e a modelagem detalhada do problema **Highest Paid Toll**, identificado na plataforma internacional UVa Online Judge sob o número **12047**. O projeto apresenta uma implementação otimizada, acompanhada dos slides de suporte utilizados para a apresentação acadêmica.

---

## 👥 Integrantes do Grupo
* **Grupo H**
* Artur da Ponte - 241038
* Gabriel Trajano - 2410361
* Davi Cysne - 2410372
* Lucas Araripe - 2310237
* Thiago Holanda - 2410384

---

## 💻 Informações do Projeto
* **Linguagem Utilizada:** Python 3 (PYTH3)
* **Bibliotecas Adotadas:** Nativas do Python (`heapq` para Min-Heap).

---

## 🚀 Como Executar a Solução

A execução não requer a instalação de nenhum pacote complementar. Certifique-se de possuir o Python 3 instalado no sistema.

1. Baixe o arquivo trab_grafos.py.
2. Insira os dados de entradas_do_problema.txt para teste, devendo resultar em 6 e -1.

---

## 💡 Modelagem do Problema e Representação Adotada

A situação proposta: mapear estradas de sentido único com cobranças de taxas em Dhaka, modelada utilizando uma estrutura de **Grafo Direcionado e Ponderado**:
* **Vértices ($N$):** Representam as cidades ou interseções físicas do mapa.
* **Arestas ($M$):** Representam as estradas de via única que interconectam as cidades.
* **Pesos ($c$):** Representam o valor do pedágio cobrado individualmente em cada estrada.

A nossa estrutura armazena o mapa simultaneamente sob duas representações de **Lista de Adjacência**: `grafo_direto` (com o sentido original das arestas) e `grafo_reverso` (onde o vetor de todas as conexões é invertido). Também mantemos um vetor plano chamado `arestas` para registrar cada rua de forma independente.

---

## 🧠 Algoritmo e Variação Utilizada

Para solucionar o problema de forma eficiente, aplicamos o algoritmo de **Dijkstra com Fila de Prioridade Mínima (`heapq`)**. O Dijkstra tradicional calcula o caminho mínimo a partir de uma origem única com custos de pesos não negativos, requisito este perfeitamente atendido pelos pedágios do problema.

### Variação: O Método do Dijkstra Duplo com Grafo Reverso
Avaliar exaustivamente todas as rotas possíveis da origem $s$ ao destino $t$ para achar o maior pedágio válido estouraria o tempo limite computacional. Para contornar essa barreira, empregamos a seguinte variação estratégica:
1. **Dijkstra Direto:** Roda no grafo padrão a partir da origem real $s$, construindo a tabela `dist_desde_s` com as menores distâncias possíveis para alcançar qualquer ponto $u$ na cidade.
2. **Dijkstra Reverso:** Roda no grafo invertido a partir do destino real $t$, construindo a tabela `dist_ate_t`. Devido à inversão de sentido, essa busca retorna de uma só vez a menor distância necessária para qualquer ponto $v$ conseguir chegar com sucesso ao destino $t$.
3. **Fórmula de Decisão:** Passamos um laço linear por todas as arestas armazenadas. Uma estrada que liga $u \to v$ com pedágio $c$ só é elegível se a soma de dist_desde_s[u] + c + dist_ate_t[v] for menor que o orçamento p.

Dessa forma, isolamos e comparamos o peso $c$ de todas as estradas matematicamente viáveis dentro do orçamento $p$ para determinar o maior valor.

---

## 📉 Análise de Complexidade

* **Complexidade de Tempo:** $\mathcal{O}(T \times (N + M) \log N)$, onde $T$ representa o número de casos de teste, $N$ a quantidade de vértices e $M$ a quantidade de arestas. O uso de uma Min-Heap garante que o relaxamento de caminhos e a remoção de nós aconteçam em escala logarítmica.
* **Complexidade de Espaço:** $\mathcal{O}(N + M)$, correspondente ao limite de armazenamento das listas de adjacência do grafo original e invertido, além dos vetores de distância computados por instância.

