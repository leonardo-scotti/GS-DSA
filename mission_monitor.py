
# Disciplina: Data Structure and Algorithms

# Integrantes:
#   Leonardo Scotti Tobias  — RM: 573305
#   Henrique de Souza Aragão — RM: 570529
#   Natan Silva da Costa     — RM: 573100

import time
import random

RESET   = "\033[0m"
BOLD    = "\033[1m"
VERDE   = "\033[92m"
AMARELO = "\033[93m"
VERMELHO= "\033[91m"
CIANO   = "\033[96m"
BRANCO  = "\033[97m"
CINZA   = "\033[90m"

historico = []
contador_leitura = [0]

def limpar_linha():
    print()

def cabecalho():
    print(CIANO + BOLD)
    print("  ========================================")
    print("             MISSION CONTROL AI           ")
    print("       Sistema de Monitoramento Espacial  ")
    print("  ========================================")
    print(RESET)

def cor_status(valor, tipo):
    if tipo == "temperatura":
        if valor > 80:
            return VERMELHO
        elif valor > 60:
            return AMARELO
        return VERDE
    elif tipo == "energia":
        if valor < 20:
            return VERMELHO
        elif valor < 40:
            return AMARELO
        return VERDE
    elif tipo == "comunicacao":
        if valor == 0:
            return VERMELHO
        elif valor < 50:
            return AMARELO
        return VERDE
    return BRANCO

def barra_progresso(valor, maximo, largura=20):
    preenchido = int((valor / maximo) * largura)
    barra = "█" * preenchido + "░" * (largura - preenchido)
    if valor / maximo > 0.6:
        cor = VERDE
    elif valor / maximo > 0.3:
        cor = AMARELO
    else:
        cor = VERMELHO
    return f"{cor}[{barra}]{RESET}"

def animacao_carregando(mensagem, duracao=1.2):
    frames = ["⠋", "⠙", "⠸", "⠴", "⠦", "⠇"]
    inicio = time.time()
    i = 0
    while time.time() - inicio < duracao:
        print(f"\r  {CIANO}{frames[i % len(frames)]}{RESET} {mensagem}...", end="", flush=True)
        time.sleep(2)
        i += 1
    print(f"\r  {VERDE}✔{RESET} {mensagem} concluído.         ")


def verificar_temperatura(temperatura):
    alertas = []
    if temperatura > 80:
        alertas.append(f"{VERMELHO}⚠  ALERTA: Superaquecimento detectado ({temperatura}°C > 80°C){RESET}")
    elif temperatura > 60:
        alertas.append(f"{AMARELO}⚡ ATENÇÃO: Temperatura elevada ({temperatura}°C){RESET}")
    return alertas

def verificar_energia(energia):
    alertas = []
    if energia < 20:
        alertas.append(f"{VERMELHO}⚠  ALERTA: Economia de energia ativada ({energia}% < 20%){RESET}")
    elif energia < 40:
        alertas.append(f"{AMARELO}⚡ ATENÇÃO: Energia abaixo do recomendado ({energia}%){RESET}")
    return alertas

def verificar_comunicacao(comunicacao):
    alertas = []
    if comunicacao == 0:
        alertas.append(f"{VERMELHO}⚠  ALERTA: Falha total de comunicação!{RESET}")
    elif comunicacao < 50:
        alertas.append(f"{AMARELO}⚡ ATENÇÃO: Sinal de comunicação fraco ({comunicacao}%){RESET}")
    return alertas

def analisar_leitura(temperatura, energia, comunicacao):
    todos_alertas = []
    todos_alertas += verificar_temperatura(temperatura)
    todos_alertas += verificar_energia(energia)
    todos_alertas += verificar_comunicacao(comunicacao)
    return todos_alertas

def status_missao(alertas):
    criticos = sum(1 for a in alertas if "ALERTA" in a)
    atencoes = sum(1 for a in alertas if "ATENÇÃO" in a)
    if criticos > 0:
        return f"{VERMELHO}{BOLD}● MISSÃO CRÍTICA{RESET}", "CRÍTICO"
    elif atencoes > 0:
        return f"{AMARELO}{BOLD}● MISSÃO EM ATENÇÃO{RESET}", "ATENÇÃO"
    else:
        return f"{VERDE}{BOLD}● MISSÃO ESTÁVEL{RESET}", "ESTÁVEL"


def inserir_dados():
    print(f"\n  {CIANO}{BOLD}== INSERIR DADOS ==========================={RESET}")
    try:
        temperatura  = float(input(f"  {BRANCO}Temperatura (°C):      {RESET}"))
        energia      = float(input(f"  {BRANCO}Nível de energia (%):  {RESET}"))
        comunicacao  = float(input(f"  {BRANCO}Comunicação (%):       {RESET}"))
    except ValueError:
        print(f"\n  {VERMELHO}Entrada inválida. Use apenas números.{RESET}")
        return

    animacao_carregando("Processando dados")
    alertas = analisar_leitura(temperatura, energia, comunicacao)
    contador_leitura[0] += 1

    leitura = {
        "leitura":      contador_leitura[0],
        "temperatura":  temperatura,
        "energia":      energia,
        "comunicacao":  comunicacao,
        "alertas":      alertas
    }
    historico.append(leitura)

    print(f"\n  {VERDE}✔ Leitura #{contador_leitura[0]} registrada com sucesso!{RESET}")
    if alertas:
        print(f"\n  {BOLD}Alertas gerados:{RESET}")
        for a in alertas:
            print(f"    {a}")
    else:
        print(f"  {VERDE}Nenhum alerta. Todos os sistemas dentro do normal.{RESET}")


def visualizar_status():
    print(f"\n  {CIANO}{BOLD}== STATUS ATUAL =========================={RESET}")

    if not historico:
        print(f"  {AMARELO}Nenhuma leitura registrada ainda.{RESET}")
        return

    u = historico[-1]
    status_txt, _ = status_missao(u["alertas"])

    print(f"\n  Leitura #{ u['leitura'] }  —  {status_txt}")
    print(f"\n  {'Temperatura':18} {cor_status(u['temperatura'], 'temperatura')}{u['temperatura']:>6.1f} °C{RESET}  "
          f"{barra_progresso(min(u['temperatura'], 100), 100)}")
    print(f"  {'Energia':18} {cor_status(u['energia'], 'energia')}{u['energia']:>6.1f} %{RESET}   "
          f"{barra_progresso(u['energia'], 100)}")
    print(f"  {'Comunicação':18} {cor_status(u['comunicacao'], 'comunicacao')}{u['comunicacao']:>6.1f} %{RESET}   "
          f"{barra_progresso(u['comunicacao'], 100)}")

    if u["alertas"]:
        print(f"\n  {BOLD}Alertas ativos:{RESET}")
        for a in u["alertas"]:
            print(f"    {a}")
    else:
        print(f"\n  {VERDE}Todos os sistemas operacionais.{RESET}")


def executar_analise():
    print(f"\n  {CIANO}{BOLD}== ANÁLISE COMPLETA ======================{RESET}")

    if not historico:
        print(f"  {AMARELO}Nenhuma leitura para analisar.{RESET}")
        return

    animacao_carregando("Analisando dados da missão", duracao=1.5)

    n = len(historico)
    total_temp  = sum(h["temperatura"] for h in historico)
    total_ener  = sum(h["energia"]     for h in historico)
    total_com   = sum(h["comunicacao"] for h in historico)
    total_alert = sum(len(h["alertas"]) for h in historico)

    media_temp  = total_temp / n
    media_ener  = total_ener / n
    media_com   = total_com  / n

    pior_leitura = max(historico, key=lambda h: len(h["alertas"]))

    print(f"\n  {BOLD}Leituras analisadas:{RESET} {n}")
    print(f"  {BOLD}Total de alertas gerados:{RESET} {total_alert}")
    print()
    print(f"  {'Média temperatura:':<28} {cor_status(media_temp,'temperatura')}{media_temp:.1f} °C{RESET}")
    print(f"  {'Média energia:':<28} {cor_status(media_ener,'energia')}{media_ener:.1f} %{RESET}")
    print(f"  {'Média comunicação:':<28} {cor_status(media_com,'comunicacao')}{media_com:.1f} %{RESET}")
    print()
    print(f"  {BOLD}Leitura mais crítica:{RESET} #{pior_leitura['leitura']} "
          f"({len(pior_leitura['alertas'])} alerta(s))")

    if n >= 2:
        primeira = len(historico[0]["alertas"])
        ultima   = len(historico[-1]["alertas"])
        if ultima > primeira:
            tendencia = f"{VERMELHO}Piora — mais alertas na última leitura{RESET}"
        elif ultima < primeira:
            tendencia = f"{VERDE}Melhora — menos alertas na última leitura{RESET}"
        else:
            tendencia = f"{AMARELO}Estável — mesmo nível de alertas{RESET}"
        print(f"  {BOLD}Tendência da missão:{RESET}  {tendencia}")


def ver_historico():
    print(f"\n  {CIANO}{BOLD}== HISTÓRICO DE LEITURAS =================={RESET}")

    if not historico:
        print(f"  {AMARELO}Nenhuma leitura registrada ainda.{RESET}")
        return

    print(f"\n  {'#':<5} {'Temp (°C)':<12} {'Energia (%)':<14} {'Comunic (%)':<14} {'Alertas':<8} {'Status'}")
    print(f"  {'─'*70}")

    for h in historico:
        _, status_str = status_missao(h["alertas"])
        if status_str == "CRÍTICO":
            cor = VERMELHO
        elif status_str == "ATENÇÃO":
            cor = AMARELO
        else:
            cor = VERDE

        print(f"  {h['leitura']:<5} "
              f"{h['temperatura']:<12.1f} "
              f"{h['energia']:<14.1f} "
              f"{h['comunicacao']:<14.1f} "
              f"{len(h['alertas']):<8} "
              f"{cor}{status_str}{RESET}")


def simular_sensores():
    print(f"\n  {CIANO}{BOLD}== SIMULAÇÃO AUTOMÁTICA ==================={RESET}")
    print(f"  {CINZA}Gerando 5 leituras automáticas...{RESET}\n")

    for i in range(5):
        temp  = round(random.uniform(15, 95), 1)
        ener  = round(random.uniform(5, 100), 1)
        com   = round(random.uniform(0, 100), 1)

        alertas = analisar_leitura(temp, ener, com)
        contador_leitura[0] += 1
        historico.append({
            "leitura":     contador_leitura[0],
            "temperatura": temp,
            "energia":     ener,
            "comunicacao": com,
            "alertas":     alertas
        })

        _, status = status_missao(alertas)
        cor = VERMELHO if status == "CRÍTICO" else (AMARELO if status == "ATENÇÃO" else VERDE)
        print(f"  Leitura #{contador_leitura[0]:>2}  T:{temp:>5.1f}°C  E:{ener:>5.1f}%  C:{com:>5.1f}%  "
              f"{cor}{status}{RESET}")
        time.sleep(2)

    print(f"\n  {VERDE}✔ Simulação concluída. {5} leituras adicionadas ao histórico.{RESET}")


def exibir_menu():
    print(f"\n  {CIANO}{'='*46}{RESET}")
    print(f"  {BOLD}  MENU PRINCIPAL{RESET}")
    print(f"  {CIANO}{'='*46}{RESET}")
    print(f"  {BRANCO}  1.{RESET}  Inserir dados manualmente")
    print(f"  {BRANCO}  2.{RESET}  Visualizar status atual")
    print(f"  {BRANCO}  3.{RESET}  Executar análise completa")
    print(f"  {BRANCO}  4.{RESET}  Histórico de leituras")
    print(f"  {BRANCO}  5.{RESET}  Simulação automática de sensores")
    print(f"  {VERMELHO}  0.{RESET}  Encerrar sistema")
    print(f"  {CIANO}{'='*46}{RESET}")


def main():
    cabecalho()
    print(f"  {CINZA}Bem-vindo ao Mission Control AI.{RESET}")
    print(f"  {CINZA}Missão: Artemis Deep Scan | Equipe: Grupo Orion{RESET}")

    while True:
        exibir_menu()
        opcao = input(f"\n  {BOLD}Escolha uma opção: {RESET}").strip()

        if opcao == "1":
            inserir_dados()
        elif opcao == "2":
            visualizar_status()
        elif opcao == "3":
            executar_analise()
        elif opcao == "4":
            ver_historico()
        elif opcao == "5":
            simular_sensores()
        elif opcao == "0":
            animacao_carregando("Encerrando sistema", duracao=1.0)
            print(f"\n  {VERDE}Sistema encerrado. Até a próxima missão! 🚀{RESET}\n")
            break
        else:
            print(f"  {AMARELO}Opção inválida. Tente novamente.{RESET}")

        input(f"\n  {CINZA}Pressione ENTER para continuar...{RESET}")


if __name__ == "__main__":
    main()
