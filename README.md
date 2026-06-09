# 🚀 Mission Control AI — Sistema de Monitoramento Espacial

**Disciplina:** Data Structure and Algorithms  
**Equipe:** Grupo Orion  

| Nome | RM |
|---|---|
| Leonardo Scotti Tobias | 573305 |
| Henrique de Souza Aragão | 570529 |
| Natan Silva da Costa | 573100 |

---

## 📋 Descrição

O **Mission Control AI** é um sistema de terminal em Python que simula o monitoramento de sensores de uma missão espacial experimental. O programa recebe dados de temperatura, energia e comunicação, analisa as condições em tempo real, emite alertas automáticos e mantém um histórico de todas as leituras realizadas.

---

## ▶️ Como executar

Requisito: Python 3.x (sem bibliotecas externas).

```bash
python mission_monitor.py
```

---

## 🗂️ Estrutura do código

```
mission_monitor.py
│
├── Constantes de cor ANSI (RESET, VERDE, VERMELHO, CIANO...)
├── historico[]           → lista global de leituras
├── contador_leitura[0]   → vetor contador mutável
│
├── cabecalho()           → exibe o banner de abertura
├── cor_status()          → retorna a cor ANSI conforme valor e tipo
├── barra_progresso()     → gera barra ASCII colorida
├── animacao_carregando() → spinner animado no terminal
│
├── verificar_temperatura()  → classifica temperatura com alertas
├── verificar_energia()      → classifica energia com alertas
├── verificar_comunicacao()  → classifica comunicação com alertas
├── analisar_leitura()       → orquestra as 3 verificações
├── status_missao()          → determina status geral da missão
│
├── inserir_dados()       → opção 1 do menu
├── visualizar_status()   → opção 2 do menu
├── executar_analise()    → opção 3 do menu
├── ver_historico()       → opção 4 do menu
├── simular_sensores()    → opção 5 do menu
│
├── exibir_menu()         → renderiza o menu principal
└── main()               → laço principal while True
```

---

## ⚙️ Lógica de decisão e alertas

### Temperatura
| Condição | Resultado |
|---|---|
| T > 80°C | ⚠ ALERTA: Superaquecimento |
| T > 60°C | ⚡ ATENÇÃO: Temperatura elevada |
| T ≤ 60°C | ✓ Normal |

### Energia
| Condição | Resultado |
|---|---|
| E < 20% | ⚠ ALERTA: Economia de energia ativada |
| E < 40% | ⚡ ATENÇÃO: Energia abaixo do recomendado |
| E ≥ 40% | ✓ Normal |

### Comunicação
| Condição | Resultado |
|---|---|
| C = 0% | ⚠ ALERTA: Falha total de comunicação |
| C < 50% | ⚡ ATENÇÃO: Sinal fraco |
| C ≥ 50% | ✓ Normal |

### Status da missão (função `status_missao()`)
| Alertas críticos | Status |
|---|---|
| ≥ 1 ALERTA | 🔴 MISSÃO CRÍTICA |
| ≥ 1 ATENÇÃO | 🟡 MISSÃO EM ATENÇÃO |
| 0 alertas | 🟢 MISSÃO ESTÁVEL |

---

## 🖥️ Demonstrações de saída

### Abertura do sistema
```
  ╔══════════════════════════════════════════════╗
  ║         🚀  MISSION CONTROL AI  🚀           ║
  ║     Sistema de Monitoramento Espacial        ║
  ╚══════════════════════════════════════════════╝

  Bem-vindo ao Mission Control AI.
  Missão: Artemis Deep Scan | Equipe: Grupo Orion
```

### Menu principal
```
  ══════════════════════════════════════════════
    MENU PRINCIPAL
  ══════════════════════════════════════════════
    1.  Inserir dados manualmente
    2.  Visualizar status atual
    3.  Executar análise completa
    4.  Histórico de leituras
    5.  Simulação automática de sensores
    0.  Encerrar sistema
  ══════════════════════════════════════════════
```

### Opção 1 — Inserir dados (cenário crítico)
```
  == INSERIR DADOS ===========================
  Temperatura (°C):      85
  Nível de energia (%):  15
  Comunicação (%):       0

  ✔ Processando dados concluído.

  ✔ Leitura #1 registrada com sucesso!

  Alertas gerados:
    ⚠  ALERTA: Superaquecimento detectado (85°C > 80°C)
    ⚠  ALERTA: Economia de energia ativada (15% < 20%)
    ⚠  ALERTA: Falha total de comunicação!
```

### Opção 2 — Visualizar status
```
  == STATUS ATUAL ==========================

  Leitura #1  —  ● MISSÃO CRÍTICA

  Temperatura         85.0 °C  [████████████████████]
  Energia             15.0 %   [███░░░░░░░░░░░░░░░░░]
  Comunicação          0.0 %   [░░░░░░░░░░░░░░░░░░░░]

  Alertas ativos:
    ⚠  ALERTA: Superaquecimento detectado (85°C > 80°C)
    ⚠  ALERTA: Economia de energia ativada (15% < 20%)
    ⚠  ALERTA: Falha total de comunicação!
```

### Opção 3 — Análise completa
```
  == ANÁLISE COMPLETA ======================

  ✔ Analisando dados da missão concluído.

  Leituras analisadas:   5
  Total de alertas:      8

  Média temperatura:     52.3 °C
  Média energia:         44.1 %
  Média comunicação:     38.7 %

  Leitura mais crítica:  #1 (3 alertas)
  Tendência da missão:   Piora — mais alertas na última leitura
```

### Opção 4 — Histórico de leituras
```
  == HISTÓRICO DE LEITURAS ==================

  #     Temp (°C)    Energia (%)   Comunic (%)   Alertas  Status
  ──────────────────────────────────────────────────────────────────
  1     85.0         15.0          0.0           3        CRÍTICO
  2     55.4         76.0          77.2          0        ESTÁVEL
  3     29.6         14.9          14.9          2        CRÍTICO
  4     35.9          6.4          46.8          2        CRÍTICO
  5     35.7         99.9          28.5          1        ATENÇÃO
```

### Opção 5 — Simulação automática
```
  == SIMULAÇÃO AUTOMÁTICA ===================
  Gerando 5 leituras automáticas...

  Leitura # 1  T: 76.8°C  E: 19.6%  C: 73.0%  CRÍTICO
  Leitura # 2  T: 55.4°C  E: 76.0%  C: 77.2%  ESTÁVEL
  Leitura # 3  T: 29.6°C  E: 14.9%  C: 14.9%  CRÍTICO
  Leitura # 4  T: 35.9°C  E:  6.4%  C: 46.8%  CRÍTICO
  Leitura # 5  T: 35.7°C  E: 99.9%  C: 28.5%  ATENÇÃO

  ✔ Simulação concluída. 5 leituras adicionadas ao histórico.
```

---

## 📐 Estruturas de dados utilizadas

| Estrutura | Uso no sistema |
|---|---|
| `list` (historico) | Armazena todas as leituras como lista de dicionários |
| `list` (contador_leitura) | Vetor de 1 elemento para contador mutável em funções |
| `dict` | Cada leitura é um dicionário com 5 campos |
| `while True` | Laço principal do menu — encerra só com opção 0 |
| `if / elif / else` | Condicionais para alertas e classificação de status |
| `for` | Percorre o histórico para análise e exibição |
| `try / except` | Validação de entrada numérica (ValueError) |
| `random` | Geração de dados simulados na opção 5 |
| `time` | Animação de spinner e delays da simulação |

---

## 🎨 Diferenciais implementados

- **Cores ANSI no terminal** — verde para normal, amarelo para atenção, vermelho para crítico
- **Barras de progresso ASCII** — visualização gráfica dos valores no status
- **Animação de carregamento** — spinner com 6 frames durante processamento
- **Simulação automática** — geração de 5 leituras aleatórias com dados realistas
- **Análise de tendência** — compara primeira e última leitura para indicar melhora ou piora

---

## 📄 Licença

Projeto acadêmico — FIAP 2026.
