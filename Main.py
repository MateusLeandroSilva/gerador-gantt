import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime, timedelta

def coletar_tarefas():
    tarefas = []
    ultima_data_fim = None

    print("\n=== GERADOR DE DIAGRAMA DE GANTT ===")
    titulo = input("Digite o título do diagrama (ou ENTER para usar 'Diagrama de Gantt'): ").strip()
    if not titulo:
        titulo = "Diagrama de Gantt"
    print()

    while True:
        nome = input("Nome da tarefa (ou ENTER para finalizar): ").strip()
        if not nome:
            break

        # Define data de início
        if ultima_data_fim is None:
            # Primeira tarefa - pergunta a data
            while True:
                inicio_str = input("Data de início (formato DD/MM/AAAA): ")
                try:
                    inicio = datetime.strptime(inicio_str, "%d/%m/%Y")
                    break
                except ValueError:
                    print("Formato de data inválido. Por favor, use DD/MM/AAAA (ex: 01/01/2023).")
        else:
            # Tarefas seguintes - começa 1 dia após a anterior
            inicio = ultima_data_fim + timedelta(days=1)
            print(f"Data de início automática: {inicio.strftime('%d/%m/%Y')}")

        # Pergunta data de fim
        while True:
            fim_str = input("Data de término (formato DD/MM/AAAA): ")
            try:
                fim = datetime.strptime(fim_str, "%d/%m/%Y")
                if fim < inicio:
                    print("A data de término não pode ser anterior à data de início!")
                    continue
                break
            except ValueError:
                print("Formato de data inválido. Por favor, use DD/MM/AAAA (ex: 01/01/2023).")

        # Calcula duração (inclusivo - conta início e fim)
        duracao = (fim - inicio).days + 1

        tarefas.append({
            "Tarefa": nome,
            "Início": inicio,
            "Fim": fim,
            "Duração": duracao
        })

        # Atualiza última data de fim
        ultima_data_fim = fim

        print(f"Tarefa adicionada! Duração: {duracao} dias\n")

    return pd.DataFrame(tarefas), titulo

def gerar_gantt(df, titulo):
    # Ordena por data de início
    df = df.sort_values(by="Início")

    fig, ax = plt.subplots(figsize=(10, len(df) * 0.6))
    cores = plt.cm.tab20.colors

    for i, (index, row) in enumerate(df.iterrows()):
        ax.barh(
            y=row["Tarefa"],
            width=(row["Fim"] - row["Início"]).days + 1,  # +1 para incluir o último dia
            left=row["Início"],
            color=cores[i % len(cores)],
            edgecolor='black'
        )
        ax.text(
            row["Fim"], i, f' {row["Fim"].strftime("%d/%m")} ({row["Duração"]}d)',
            va='center', fontsize=8
        )

    ax.set_xlabel("Data")
    ax.set_ylabel("Tarefas")
    ax.set_title(titulo)
    ax.grid(True, axis='x', linestyle='--', alpha=0.5)

    plt.tight_layout()
    plt.show()

# Execução principal
if __name__ == "__main__":
    df_tarefas, titulo = coletar_tarefas()
    if not df_tarefas.empty:
        print("\n=== RESUMO DAS TAREFAS ===")
        print(df_tarefas.to_string(index=False))
        gerar_gantt(df_tarefas, titulo)
    else:
        print("Nenhuma tarefa informada.")