# 📊 Gerador de Diagrama de Gantt - Python

Sistema interativo para criação de diagramas de Gantt desenvolvido em Python, ideal para gestão de projetos industriais e controle de cronogramas de produção.

> **📌 Nota:** Este é um projeto autoral desenvolvido para fins educacionais e de demonstração. A MetalWorks Engenharia Industrial Ltda. é uma empresa fictícia criada exclusivamente para contextualizar o uso prático do sistema.

## 🏭 Contexto do Projeto

Este projeto foi desenvolvido para auxiliar empresas como a **MetalWorks Engenharia Industrial Ltda.** no planejamento e acompanhamento visual de suas operações de produção e montagem.

### Sobre a MetalWorks (Empresa Fictícia)

- **Setor:** Fabricação e montagem de estruturas metálicas
- **Localização:** Campinas – SP
- **Funcionários:** 85 colaboradores
- **Área fabril:** 4.500 m²
- **Fundação:** 2012
- **Capacidade:** 12 toneladas de estrutura metálica por semana

**Especialidades:**
- Estruturas metálicas para galpões
- Mezaninos industriais
- Coberturas metálicas
- Obras industriais customizadas

**Descrição Geral da Empresa:**

A MetalWorks Engenharia Industrial é uma empresa especializada na produção de estruturas metálicas para galpões, mezaninos, coberturas e obras industriais. Atua desde o desenvolvimento dos projetos estruturais até a fabricação, pintura e montagem no local do cliente.

Seu processo produtivo é organizado em etapas bem definidas, seguindo normas técnicas e padrões de qualidade que garantem precisão, segurança e durabilidade das estruturas fabricadas.

## 🎯 Funcionalidades

- ✅ Entrada interativa de tarefas via terminal
- ✅ Cálculo automático de duração (contagem inclusiva de dias)
- ✅ Sequenciamento automático de tarefas
- ✅ Geração de gráfico de Gantt colorido
- ✅ Exportação visual com datas e durações
- ✅ Suporte a projetos de múltiplas etapas

## 📋 Pré-requisitos

```bash
Python 3.7+
pandas
matplotlib
```

## 🚀 Instalação

1. Clone o repositório:
```bash
git clone https://github.com/seu-usuario/gerador-gantt.git
cd gerador-gantt
```

2. Instale as dependências:
```bash
pip install pandas matplotlib
```

## 💻 Como Usar

Execute o script:
```bash
python gantt_generator.py
```

### Passo a passo:

1. **Defina o título do projeto** (ou pressione ENTER para usar o padrão)
2. **Insira o nome da primeira tarefa**
3. **Digite a data de início** no formato DD/MM/AAAA
4. **Digite a data de término** no formato DD/MM/AAAA
5. **Continue adicionando tarefas** (as próximas começam automaticamente após a anterior)
6. **Pressione ENTER** sem digitar nada para finalizar
7. **Visualize o diagrama** gerado automaticamente

## 🔧 Processo Produtivo da MetalWorks

A empresa possui um fluxo produtivo dividido em cinco setores principais:

### 1. Almoxarifado e Recebimento de Materiais
Onde chegam perfis metálicos, chapas, vigas e insumos. Todo material passa por inspeção e conferência.

### 2. Corte e Preparação
Equipamentos como plasma CNC, serra de fita industrial e máquinas de rebarbação são utilizados para o preparo das peças.

### 3. Montagem e Soldagem
As peças cortadas são montadas e soldadas conforme o desenho técnico. É o setor com maior número de operadores.

### 4. Pintura e Acabamento
O setor aplica base anticorrosiva e acabamento final, seguindo exigências do cliente e da obra.

### 5. Expedição e Montagem na Obra
Após concluídas, as peças são transportadas por caminhões e montadas no local por uma equipe especializada.

## 📊 Exemplo de Uso Real - Projeto Simulado

### Projeto: Montagem de Galpão Industrial 25m x 50m

**Dados do Projeto:**
- **Estrutura:** 40 toneladas de aço
- **Cliente:** Indústria do setor alimentício
- **Duração total:** 89 dias (01/01/2025 a 30/03/2025)

Para esta simulação, a MetalWorks recebeu uma demanda para fabricar e montar uma estrutura metálica para um galpão de 25m x 50m, totalizando aproximadamente 40 toneladas de aço.

**Cronograma Executado:**

| Atividade | Início | Término | Duração |
|-----------|---------|----------|---------|
| Preparação do terreno | 01/01/2025 | 05/01/2025 | 5 dias |
| Fundação e base estrutural | 06/01/2025 | 20/01/2025 | 15 dias |
| Montagem dos pilares metálicos | 21/01/2025 | 30/01/2025 | 10 dias |
| Instalação das vigas principais | 31/01/2025 | 10/02/2025 | 11 dias |
| Colocação das tesouras do telhado | 11/02/2025 | 20/02/2025 | 10 dias |
| Fixação das telhas metálicas | 21/02/2025 | 05/03/2025 | 13 dias |
| Instalação das paredes laterais | 06/03/2025 | 18/03/2025 | 13 dias |
| Montagem das portas e portões | 19/03/2025 | 25/03/2025 | 7 dias |
| Inspeção e ajustes finais | 26/03/2025 | 30/03/2025 | 5 dias |

### Etapas da Ordem de Produção (OP) Simulada:

1. **Recebimento dos materiais** – 2 dias
2. **Corte e preparação das peças** – 5 dias
3. **Soldagem e montagem das vigas** – 7 dias
4. **Pintura e acabamento** – 4 dias
5. **Transporte até o cliente** – 2 dias
6. **Montagem final da estrutura** – 10 dias

Essa OP foi usada como base para gerar o Diagrama de Gantt e simular o cronograma completo do projeto.

## 📸 Exemplo de Visualização

O diagrama gerado mostra:
- Barras horizontais coloridas para cada tarefa
- Linha do tempo com datas
- Duração de cada atividade em dias
- Sequenciamento visual das etapas
- Datas de término com formato DD/MM

## ⚙️ Detalhes Técnicos

### Cálculo de Duração (Contagem Inclusiva)

**IMPORTANTE:** A contagem de dias é **inclusiva**, ou seja, conta tanto o dia de início quanto o dia de término.

**Exemplo:**
- Início: 01/01/2025
- Fim: 05/01/2025
- **Duração: 5 dias** (01, 02, 03, 04, 05)

Isso reflete a realidade operacional onde tanto o primeiro quanto o último dia são considerados dias úteis de trabalho.

**Implementação no código:**
```python
# Calcula duração (inclusivo - conta início e fim)
duracao = (fim - inicio).days + 1
```

### Cores do Diagrama
Utiliza a paleta `tab20` do matplotlib, garantindo distinção visual entre até 20 tarefas diferentes.

### Sequenciamento Automático
Após a primeira tarefa, as seguintes começam automaticamente no dia seguinte ao término da tarefa anterior, otimizando o fluxo de entrada de dados.

## 🔧 Estrutura do Código

```python
def coletar_tarefas():
    # Coleta interativa de tarefas
    # Retorna DataFrame com todas as informações

def gerar_gantt(df, titulo):
    # Gera o gráfico de Gantt
    # Exibe visualmente o cronograma
```

## 🤝 Contribuindo

Contribuições são bem-vindas! Sinta-se à vontade para:

1. Fazer fork do projeto
2. Criar uma branch para sua feature (`git checkout -b feature/NovaFuncionalidade`)
3. Commit suas mudanças (`git commit -m 'Adiciona nova funcionalidade'`)
4. Push para a branch (`git push origin feature/NovaFuncionalidade`)
5. Abrir um Pull Request

## 📝 Melhorias Futuras

- [ ] Exportação para PDF
- [ ] Importação de dados via CSV/Excel
- [ ] Interface gráfica (GUI) com tkinter ou PyQt
- [ ] Cálculo de dias úteis (excluindo finais de semana e feriados)
- [ ] Marcos (milestones) e dependências entre tarefas
- [ ] Indicadores de progresso real vs planejado
- [ ] Exportação para MS Project/Primavera
- [ ] Recursos e alocação de equipe
- [ ] Caminho crítico (Critical Path Method - CPM)
- [ ] Gráfico de recursos (Resource Histogram)

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo `LICENSE` para mais detalhes.

## 👥 Autor

**Projeto Autoral** desenvolvido como estudo de caso para demonstrar a aplicação de Python na gestão de projetos industriais.

**Importante:** Este é um projeto autoral criado para fins educacionais. A MetalWorks Engenharia Industrial Ltda. é uma empresa fictícia utilizada como cenário de aplicação prática do sistema de geração de diagramas de Gantt.

## 📞 Contato

Para dúvidas ou sugestões, abra uma issue no repositório.

---

⭐ **Se este projeto foi útil para você, considere dar uma estrela no GitHub!**

## 📚 Referências

- [Matplotlib Documentation](https://matplotlib.org/)
- [Pandas Documentation](https://pandas.pydata.org/)
- [Diagrama de Gantt - Wikipedia](https://pt.wikipedia.org/wiki/Diagrama_de_Gantt)
- [Gerenciamento de Projetos - PMI](https://www.pmi.org/)