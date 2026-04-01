# Padrão de Avaliação (Evaluation and Monitoring Pattern)

Este diretório contém o padrão **LLM-as-a-Judge** (LLM como Juiz), que permite que um agente avalie objetivamente a qualidade das respostas de outro.

### O que é?
O padrão de Avaliação é uma técnica de auto-monitoria e auto-correção, onde um agente atua como juiz para verificar a qualidade, segurança e corretude das análises feitas por outros agentes.

### O que faz?
Ele fornece uma camada extra de confiança, verificando se a análise inicial é fundamentada, correta e útil. Em vez de confiar cegamente na primeira análise do modelo, ele aplica uma auditoria.

### Como funciona?
O ciclo de funcionamento é:
1.  **Analisa (Analysis):** O `CodeAnalyzer` faz a investigação inicial do código.
2.  **Julga (Judge):** O `LLMJudge` avalia a análise inicial comparando-a com o código fonte (e opcionalmente com um "ground truth").
3.  **Avalia (Evaluation):** O `LLMJudge` atribui pontuações para métricas específicas (clareza, corretude, utilidade, profundidade).
4.  **Métricas (Metrics):** O `MetricsCollector` registra dados de execução como latência, tokens usados e a pontuação do juiz.

### Como opera neste projeto?
No `EvaluationAgent` (`core.py`), o agente realiza uma análise de código e, logo após, chama o `LLMJudge` para avaliar sua própria performance. O resultado é exibido através do `EvaluationDisplay`, mostrando os scores das métricas (0 a 10) e summary de execução. Esse padrão é essencial para monitorar a confiabilidade das análises automáticas no projeto.
