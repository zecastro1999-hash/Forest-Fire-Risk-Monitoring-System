# 🔥 Forest Fire Risk Monitoring (AP 2026)

Aplicação de consola em Python para monitorização, análise e simulação de risco de incêndio florestal a partir de grelhas de dados regionais (cenário ANEPC / ICNF).

Desenvolvido no âmbito da unidade curricular de **Algoritmia e Programação** (2026/2027).

---

## 👥 Grupo e Distribuição de Tarefas

| Membro | Nº de Aluno | Tarefas  |
| :--- | :---: | :--- | 
| **José Castro**  | `[Nº 55783]` | 1 (Load), 8 (Fire Spread - 1 step),13 (Report File), 16 (Firebreak Test) |
| **Tiago Ribeiro**  | `[Nº 55252] ` | 2 (Display), 10 (Multi-day Evolution), 14 (Firefighting Teams) |
| **Miguel Bernardes**  | `[Nº 56017]` | 3 (Risk Map), 7 (Watchtower), 11 (Evacuation Route) |
| **Manuel Taboada**  | `[Nº 55349]` | 4 (Weather Adjustment), 9 (Full Simulation) , 12 (Fuel Clusters)|
| **Vitor Amorim**  | `[Nº 55612]` | 5 (Statistics) , 6 (Firebreak Candidates) , 15 (Safest Crossing Route)|

---

## ⚙️ Requisitos e Execução

* **Python 3.10+** (apenas biblioteca standard — não requer instalação de pacotes externos).

Para arrancar o programa a partir da raiz do projeto:

```bash
python Main.py
```

*(Em Linux/macOS, usar `python3 Main.py`.)*

Ao executar, surge um menu interativo com as opções **1 a 16** e **0** para sair. Todas as tarefas que dependem de dados exigem que um ficheiro válido seja carregado primeiro através da opção **1** (à exceção da opção **10**, que lê diretamente uma pasta de ficheiros).

---

## 📂 Estrutura do Projeto

O programa principal `Main.py` é **totalmente autónomo** (apenas biblioteca standard do Python, sem imports externos nem variáveis globais) — o estado atual (`cabecalho` e `matriz`) é gerido dentro da função `main()` e passado por parâmetro às funções.

```text
Forest-Fire-Risk-Monitoring-System/
├── Main.py                # Programa principal autónomo (auxiliares, Tarefas 1–16 e menu)
├── checkpoint/            # Ficheiros individuais autónomos para o checkpoint do Moodle
│   ├── T1_Jose_Castro_55783.py
│   ├── T2_Tiago_Ribeiro_55252.py
│   ├── T3_Miguel_Bernardes_56017.py
│   ├── T4_Manuel_Taboada_55349.py
│   └── T5_Vitor_Amorim_55612.py
├── data/                  # Ficheiros de teste (Valboom.txt, dia1.txt, dia2.txt)
├── José_Castro/           # Módulos individuais originais (T1, T8, T13, T16)
├── Tiago_Ribeiro/         # Módulos individuais originais (T2, T10, T14)
├── Miguel Bernardes/      # Módulos individuais originais (T3, T7, T11)
├── Manuel Taboada/        # Módulos individuais originais (T4, T9, T12)
├── Vitor Amorim/          # Módulos individuais originais (T5, T6, T15)
└── README.md              # Este ficheiro
```

---

## 📄 Formato dos Ficheiros de Entrada

Os ficheiros `.txt` devem seguir estritamente esta estrutura:

1. **Cabeçalho:** `Região; AAAA/MM/DD; HH:MM` (separado por ponto e vírgula).
2. **Dimensões:** `linhas colunas` (dois inteiros positivos).
3. **Matriz:** uma linha por fila da grelha, com inteiros separados por um ou mais espaços. O valor `-1` representa terreno não combustível (ex.: rios, estradas) e é o único valor negativo permitido.

Exemplo (`Valbom.txt`):

```text
Valbom; 2026/07/14; 15:30
6 8
12 18 25 -1 67 88 72 80
8 14 33 -1 75 90 78 75
5 11 38 22 81 85 67 68
9 -1 -1 -1 -1 28 -1 -1
6 13 35 58 62 77 41 19
3 7 21 44 69 83 55 26
```

Se o ficheiro contiver dimensões inconsistentes, valores não inteiros ou valores negativos diferentes de `-1`, o programa apresenta uma mensagem de erro descritiva e mantém os dados previamente carregados intactos.

---

## 🌡️ Classificação de Risco

| Índice | Nível | Letra (Mapa de Risco) | Símbolo (Relatório - Tarefa 13) |
| :---: | :--- | :---: | :---: |
| `-1` | Não combustível | `.` | `~` |
| `0 – 19` | Low (Baixo) | `L` | `.` |
| `20 – 39` | Moderate (Moderado) | `M` | `:` |
| `40 – 59` | High (Elevado) | `H` | `+` |
| `60 – 79` | Very high (Muito elevado) | `V` | `*` |
| `≥ 80` | Maximum (Máximo) | `X` | `#` |

---

## 🛠️ Funcionalidades Implementadas

### Obrigatórias
1. **Load:** Carrega e valida um ficheiro de dados sem variáveis globais.
2. **Display:** Imprime a matriz alinhada à direita em colunas de largura uniforme (`--` para células `-1`).
3. **Risk Map:** Converte e exibe a grelha com os respetivos níveis de risco (`L`, `M`, `H`, `V`, `X`, `.`).
4. **Weather Adjustment:** Aplica um ajuste percentual `p` às células combustíveis (modificando a matriz em memória) com arredondamento simétrico (`0.5` para cima) e limite inferior `0`.
5. **Statistics:** Calcula percentagens por nível, média e valor máximo (primeira ocorrência em ordem *row-major*) apenas sobre células combustíveis.
6. **Firebreak Candidates:** Lista linhas e colunas com pelo menos 50% de células não combustíveis.
7. **Watchtower Placement:** Determina a janela `K × K` (`K` ímpar válido) com maior média de células combustíveis (comparada a 2 casas decimais; desempate a Norte, depois Oeste).
8. **Fire Spread (1 step):** Simula 1 passo simultâneo de propagação a partir de uma célula de ignição e direção de vento (`N`, `S`, `E`, `W`).
9. **Full Simulation:** Executa passos sucessivos até estabilização, apresentando passos com alteração, percentagem ardida e mapa final.
10. **Multi-day Evolution:** Carrega todos os `.txt` de uma pasta, ordena cronologicamente, calcula alterações de nível consecutivas e lista as 3 células com maior subida entre a primeira e a última medição.

### Extras
11. **Shortest Evacuation Route:** Calcula o caminho mais curto (BFS) desde uma aldeia até uma célula da fronteira passando apenas por células `L` ou `M`.
12. **Fuel Clusters:** Identifica componentes conexos (adjacência 4-direções) acima de um nível mínimo, ordenados por tamanho decrescente.
13. **Report File:** Gera um ficheiro de texto com cabeçalho, matriz, mapa de símbolos e estatísticas.
14. **Firefighting Teams:** Posiciona até `N` equipas numa cópia da matriz, criando faixas de contenção (`-1`) na célula combustível com mais vizinhos (8 direções) de nível `H`, `V` ou `X`.
15. **Safest Crossing Route:** Determina a travessia Oeste → Este que minimiza o valor máximo de risco atravessado (*minimax path*), desempatando pela menor linha na fronteira Este.
16. **Firebreak Test:** Compara a simulação completa com e sem aceiro artificial numa linha (`R`) ou coluna (`C`) para avaliar se uma aldeia fica protegida.

---

## 📝 Decisões de Implementação

* **Convenção do vento (Tarefas 8, 9 e 16):** O vento inserido indica de onde sopra (ex.: vento de `E` empurra o fogo para Oeste, permitindo que o vizinho a Oeste de nível `M` também arda).
* **Propagação simultânea:** Cada passo é calculado a partir do estado no início do passo para evitar propagação em cadeia dentro da mesma iteração.
* **Arredondamento (Tarefa 4):** Em vez da função nativa `round()` (que usa *round-half-to-even*), utiliza-se arredondamento *half-up* para respeitar o enunciado (ex.: `100.5 → 101`).
* **Imutabilidade controlada:** Apenas a Tarefa 4 altera a matriz carregada; as Tarefas 14 e 16 operam sempre sobre cópias independentes.
* **Validação de coordenadas:** Todas as entradas de utilizador são validadas quanto a tipo, formato e limites da grelha (`0 <= r < linhas`, `0 <= c < colunas`), sem encerrar o programa em caso de erro.
