# Padrão de Raciocínio (Reasoning Pattern)

Este diretório contém a implementação do agente baseado no padrão **ReAct** (Reasoning and Acting).

### O que é?
O padrão de Raciocínio (Reasoning) é uma abordagem onde o agente não apenas gera uma resposta direta, mas segue um processo deliberativo de "pensamento" antes de agir. Ele utiliza a técnica **ReAct**, que combina raciocínio estruturado com a execução de tarefas.

### O que faz?
Ele decompõe a análise de um código em várias etapas lógicas, simulando o processo de pensamento de um desenvolvedor sênior. Em vez de uma única chamada ao modelo, ele realiza múltiplas iterações de análise focada.

### Como funciona?
O ciclo de funcionamento segue o modelo:
1.  **Pensa (Think):** O agente analisa o contexto atual e decide o que investigar.
2.  **Age (Act):** Executa uma sub-tarefa de análise específica (ex: verificar segurança).
3.  **Observa (Observe):** Avalia o resultado da ação anterior.
4.  **Repete:** Usa a observação para alimentar o próximo passo de pensamento.

### Como opera neste projeto?
Neste projeto, o `ReasoningAgent` (`core.py`) coordena o `CodeAnalyzer` para realizar 5 passos fundamentais de análise em um snippet de código:
*   **Análise Inicial:** Estrutura e componentes.
*   **Segurança:** Vulnerabilidades e riscos.
*   **Performance:** Gargalos e ineficiências.
*   **Corretude:** Erros lógicos e bugs.
*   **Recomendações:** Sugestões concretas de melhoria.

O resultado é exibido passo a passo através do `ReasoningDisplay`, permitindo que o usuário acompanhe todo o "raciocínio" do agente.
