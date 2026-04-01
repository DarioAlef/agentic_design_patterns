# Padrão de Aprendizado (Learning and Adaptation Pattern)

Este diretório contém a implementação do agente baseado no padrão **Learning from Feedback** (Aprendizado por Feedback).

### O que é?
O padrão de Aprendizado permite que o agente evolua sua performance baseada em experiências anteriores e feedback humano, adaptando sua estratégia para melhorar a utilidade de suas respostas ao longo do tempo.

### O que faz?
Ele implementa um ciclo contínuo de aprendizado onde o agente seleciona uma estratégia, executa a análise, recebe feedback e ajusta sua "base de conhecimento" interna para otimizar futuras escolhas.

### Como funciona?
O ciclo de funcionamento segue as fases:
1.  **Exploração (Explore/Exploit):** O `StrategyManager` decide qual estratégia usar (ex: Foco em Segurança, Análise Estrutural, Performance).
2.  **Ação (Action):** O `LLMClient` executa a análise com o "prompt enhancement" da estratégia escolhida.
3.  **Feedback (Reward):** O `FeedbackProcessor` solicita uma nota para o usuário (0 a 10).
4.  **Aprendizado (Learn):** O agente mapeia a nota recebida para a tarefa e estratégia usadas, atualizando sua base de conhecimento para favorecer estratégias com notas maiores no futuro.

### Como opera neste projeto?
No `LearningAgent` (`core.py`), o agente realiza uma análise com aprendizado iterativo:
*   **Seleção de Estratégia:** Usa um mecanismo que equilibra o uso do que já sabe (exploit) com a experimentação de novas abordagens (explore).
*   **Processamento de Feedback:** Ajusta a taxa de exploração baseada na satisfação do usuário.
*   **Base de Conhecimento:** Armazena localmente o que aprendeu para refinar suas futuras interações com códigos similares.

O progresso do aprendizado é visualizado no `LearningDisplay`, mostrando o crescimento da base de conhecimento e a eficácia das estratégias.
