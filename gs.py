dados_sensores = []
def descrição_do_projeto() -> None:
    print("\nEste sistema realiza o monitoramento estrutural de aeronaves\n"
        "por meio de sensores acústicos de alta frequência.\n"
        "Funcionalidades:\n"
        "  • Registro de telemetria de voo\n"
        "  • Filtragem de anomalias estruturais (microfissuras)\n"
        "  • Painel de indicadores de risco\n"
        "O sistema utiliza frequências acima de 250 kHz para detectar\n"
        "microfissuras ativas em fibra de carbono.")

def registrar_telemetria_de_voo(dados_sensores: list) -> list:
    while True:
        altitude   = float(input('Qual foi altitude atingida?: '))
        velocidade = float(input('Qual foi velocidade atingida?: '))
        temperatura= float(input('Qual foi temperatura atingida?: '))
        vibracoes  = float(input('Qual foi a frequencia em kHz atingida?: '))

        print('\n=== Revisando as informações recebidas ===')
        print(f'Altitude   : {altitude} m')
        print(f'Velocidade : {velocidade} km/h')
        print(f'Temperatura: {temperatura} °C')
        print(f'Vibrações  : {vibracoes} kHz')

        dados = [altitude, velocidade, temperatura, vibracoes]

        while True:     
            verificacao = input('\nAs informações acima estão corretas? (sim/não): ')
            if verificacao.lower() in ["sim", "s"]:
                dados_sensores.append(dados)
                print('Dados salvos com sucesso!!')
                return dados_sensores  
            elif verificacao.lower() in ["não", "n", "nao"]:
                print("\nDigite as informações novamente.\n")
                break  
            else:
                print("Resposta inválida. Digite sim ou não.")
                

def filtrar_anomalias(registros: list) -> list:
    anomalias = []
    for dados in registros:
        if len(dados) < 4:
            continue
        vibracoes = dados[3]
        if vibracoes > 250:
            anomalias.append(dados)
        elif vibracoes == 250:
            continue
        else:
            continue
    return anomalias

def exibir_anomalias(dados_sensores: list) -> None:
    print('\n=== Iniciando verificação de anomalias ===')
    if not dados_sensores:
        print('Nenhum dado registrado. Execute o item 2 primeiro.')
        return
    anomalias = filtrar_anomalias(dados_sensores)
    print(f'Registros analisados : {len(dados_sensores)}')
    print(f'Anomalias detectadas : {len(anomalias)}')
    if anomalias:
        print('\n── Registros com microfissuras ativas ──')
        for i, dados in enumerate(anomalias, start=1):
            print(f'  [{i}] Altitude: {dados[0]} m | '
                  f'Temperatura: {dados[2]} °C | '
                  f'Frequência: {dados[3]} kHz')
    else:
        print('  Nenhuma anomalia detectada.')

def calcular_risco(vibracoes: float) -> str:
    if vibracoes <= 50:
        return 'SEGURO'
    elif vibracoes <= 100:
        return 'BAIXO'
    elif vibracoes <= 150:
        return 'MODERADO'
    elif vibracoes <= 200:
        return 'ALTO'
    elif vibracoes <= 250:
        return 'RISCO DE PERDA'
    elif vibracoes <= 350:
        return 'CRITICO'
    else:
        return 'PERDA TOTAL'

def painel_de_indicadores(dados_sensores: list) -> None:
    if not dados_sensores:
        print('Nenhum dado registrado. Execute o item 2 primeiro.')
        return
    print(f'\n  Voos registrados : {len(dados_sensores)}')
    print('\n── Avaliação por voo ──')
    for i, dados in enumerate(dados_sensores, start=1):
        vibracoes = dados[3]
        nivel     = calcular_risco(vibracoes)
        print(f'\n  [{i}] Altitude: {dados[0]} m | '
              f'Velocidade: {dados[1]} km/h | '
              f'Temperatura: {dados[2]} °C | '
              f'Frequência: {vibracoes} kHz')
        match nivel:
            case "SEGURO":
                print('       Nível:  SEGURO — Estrutura dentro dos parâmetros normais.')
            case "BAIXO":
                print('       Nível:  BAIXO — Monitorar nas próximas horas.')
            case "MODERADO":
                print('       Nível:  MODERADO — Inspeção preventiva recomendada.')
            case "ALTO":
                print('       Nível:  ALTO — Inspeção imediata necessária!')
            case "RISCO DE PERDA":
                print('       Nível:  RISCO DE PERDA — Manutenção emergencial!')
            case "CRITICO":
                print('       Nível:  CRÍTICO — AERONAVE EM SOLO!')
            case "PERDA TOTAL":
                print('       Nível:  PERDA TOTAL — AERONAVE EM SOLO!')
            case _:
                print('       Nível:  INDEFINIDO — Dados insuficientes.')

# ── Menu principal ───────────────────────────────────────────

while True:
    print('\nBem-Vindos ao projeto T.A.P.S (Tank Acoustic Predictive System)')
    print('\n=== Escolha uma das opções abaixo ===')
    print("""
        1- Descrição do Projeto
        2- Registrar Telemetria do Voo
        3- Filtrar Anomalias Estruturais
        4- Painel de Indicadores de Risco
        5- Encerrar Sistema
    """)
    opcao = input("Escolha: ")
    match opcao:
        case '1':
            descrição_do_projeto()
        case '2':
            dados_sensores = registrar_telemetria_de_voo(dados_sensores)
        case '3':
            exibir_anomalias(dados_sensores)
        case '4':
            painel_de_indicadores(dados_sensores)
        case '5':
            print('Encerrando o programa...')
            break
        case _:
            print('Opção inválida. Digite um número de 1 a 5.')