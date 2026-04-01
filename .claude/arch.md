# Arquitetura e Padrões de Design de Agentes

Este documento (`arch.md`) detalha a arquitetura técnica do projeto **Agentic Design Patterns**, explicando como o sistema está estruturado e documentando o fluxo e funcionamento dos três padrões de design de agentes (Agentic Patterns) implementados.

---

## 1. Estrutura Arquitetural

O projeto foi refatorado para ter uma arquitetura modularizada, clara e escalável. O núcleo da inteligência artificial reside no diretório `src/agents`, sendo subdividido em camadas de responsabilidade:

*   **`src/agents/patterns`**: Onde os padrões orquestradores (Reasoning, Evaluation, Learning) habitam. O `core.py` de cada pasta é o orquestrador que coordena o LLM com o fluxo de trabalho desenhado.
*   **`src/agents/behaviors/prompts.py`**: Repositório central de prompts. Ele age como um orquestrador de instruções, impedindo que textos longos fiquem espalhados pelos arquivos e facilitando ajustes no comportamento da IA.
*   **`src/agents/agent_strategies`**: Armazena lógicas de execução intercambiáveis usadas pelo padrão Learning (ex: _SecurityFirstStrategy_, _PerformanceFocusedStrategy_).
*   **`src/display`**: Camada de apresentação no console utilizando a biblioteca *Rich*. Ela separa a lógica dos agentes do feedback visual enviado ao usuário.
*   **`src/providers/llm_client.py`**: Camada de abstração que fala diretamente com as APIs (neste caso, a Groq API). Assim, se mudar o modelo/provedor, os agentes não precisam ser refatorados.

---

## 2. O Funcionamento dos Padrões (Agentic Patterns)

A seguir detalhamos o fluxo operacional e funcionalidade de cada um dos padrões desenvolvidos:

### 2.1. Padrão de Raciocínio (`ReasoningAgent` / ReAct)
**Conceito**: Simula um raciocínio lógico em passos iterativos (_Think &rarr; Act &rarr; Observe &rarr; Think Again_), similar a de um desenvolvedor humano sênior resolvendo um problema.

**Fluxo de Execução**:
1.  **Entrada**: O agente recebe um trecho de código (`code_snippet`).
2.  **Iterações de Raciocínio (5 etapas sequenciais)**:
    *   `Initial Analysis`: Analisa componentes e entende o contexto do código.
    *   `Security Analysis`: Inspeciona código atrás de vulnerabilidades (SQL injetion, path traversal, etc).
    *   `Performance Analysis`: Busca ineficiências como complexidade alta ou vazamento de recursos.
    *   `Correctness Analysis`: Identifica bugs e falhas lógicas ("loop infinito").
    *   `Recommendations`: Sintetiza tudo em uma série de recomendações conclusivas e sugeridas de código.
3.  **Encadeamento de Contexto**: A mágica do ReAct aqui é que o resultado de cada iteração anterior é injetado como _contexto_ na iteração seguinte (ex: a Análise de Performance avalia a Inicial e a de Segurança). O LLM desenvolve a resposta sobre o que ele mesmo construiu passo-a-passo.
4.  **Saída**: Apresentação visual da linha de raciocínio passo a passo via console.

---

### 2.2. Padrão de Avaliação (`EvaluationAgent` / LLM-as-a-Judge)
**Conceito**: Cria um sistema de auditoria onde as saídas geradas por uma IA são automaticamente revisadas e avaliadas por outra IA atuando como "Juiz", evitando alucinações e garantindo um padrão alto de qualidade na entrega.

**Fluxo de Execução**:
1.  **Análise Primária**: O `CodeAnalyzer` gera uma análise básica do código fornecido em um único passo.
2.  **Preparando o Tribunal**: O orquestrador pega essa análise e o código original e envia para o `LLMJudge`.
3.  **Auditoria LLM**: O `LLMJudge` recebe um prompt sistemático que as avalia através de quatro parâmetros pré-definidos que esperam um objeto `JSON`:
    *   _Completeness_: A análise falhou em identificar coisas óbvias?
    *   _Accuracy_: Os apontamentos da IA estavam errados?
    *   _Clarity_: A linguagem usada é compreensível?
    *   _Actionability_: As soluções apresentadas dão boas bases de correção?
4.  **Métricas**: O `MetricsCollector` atua medindo fatores externos, como tokens gastos, latência imposta pela chamada judicial (ping no modelo extra) e converte as pontuações avaliadas em um sumário agregador para visualização.

---

### 2.3. Padrão de Aprendizado (`LearningAgent` / Feedback Loop & Adaptation)
**Conceito**: Permite que o agente ajuste seu próprio comportamento mediante feedbacks humanos, garantindo que o agente evolua no tempo em vez de cometer erros iguais recursivamente e iterando de forma probabilística os melhores abordagens para um problema.

**Fluxo de Execução**:
1.  **Chave da Tarefa (Task Key)**: Quando o código chega, o sistema isola uma 'assinatura' parcial deste código. O agente mapeia as soluções no escopo de _"tipos parecidos de problemas logísticos"_.
2.  **Seleção de Estratégia**: O `StrategyManager` aplica um algoritmo do tipo "Explore/Exploit". O comportamento inicial varia entre adotar diferentes estratégias (ex: focar na performance ou na segurança geral). Essa exploração probabilística determina qual "Strategy" de injecção (um append ao _prompt base_ do LLM) vai ser injetada.
3.  **Decisão Baseada em Conhecimento**: Se o arquivo for avaliado novamente ou as métricas passadas indicarem o caminho, a probabilidade entre tentar "uma nova estratégia" versus "apostar na estratégia mais bem avaliada (nota antiga)" decai de forma que a melhor se consolida `(decay = 0.95)`, garantindo consistência ao longo do tempo.
4.  **Feedback & Adaptação**: O desenvolvedor (Humano) envia uma nota de avaliação pro output retornado (`score: 0-10`). O `FeedbackProcessor` ajusta então a taxa de exploração de acordo. Se o `score` foi ruim, aumentasse a "taxa de tentativa" na próxima para forçar o robô a inovar. A IA literalmente aprende o que agrada e ajuda mais.
