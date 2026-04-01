# ⚡ Guia Rápido - Padrões de Design de Agentes

Bem-vindo ao projeto **Agentic Design Patterns**! Este guia vai colocá-lo operacional em minutos.

---

## 🚀 Comece em 3 Passos

### 1️⃣ Configure a API Groq

```bash
# Copie o arquivo de exemplo
cp .env.example .env

# Edite .env e adicione sua chave de API
# GROQ_API_KEY=gsk_seu_token_aqui
```

> 💡 **Não tem chave API?** Obtenha uma gratuitamente em [console.groq.com](https://console.groq.com)

### 2️⃣ Instale as Dependências

```bash
# Usando pip (recomendado)
pip install -e .

# Ou usando uv (mais rápido)
uv sync

# Dependências incluem:
# - groq (cliente LLM)
# - typer (CLI framework)
# - rich (formatação de console)
# - python-dotenv (variáveis de ambiente)
```

### 3️⃣ Execute sua Primeira Demo

```bash
python main.py demo-all
```

Você verá os 3 padrões de design executando sequencialmente! ✨

---

## 📚 Estrutura do Projeto

Depois da refatoração, o projeto está bem organizado:

```
src/
├── patterns/              # Os 3 padrões de design de agentes
│   ├── reasoning/        # Padrão ReAct (raciocínio passo-a-passo)
│   ├── learning/         # Padrão Learning (feedback & adaptação)
│   └── evaluation/       # Padrão Evaluation (LLM-as-a-Judge)
├── clients/              # Integração com APIs
│   └── llm_client.py    # Wrapper centralizado para Groq
├── display/              # Visualização no console
│   ├── formatter.py     # Factory para componentes Rich
│   ├── reasoning_display.py
│   ├── learning_display.py
│   └── evaluation_display.py
├── analysis/             # Lógica compartilhada
│   └── prompts.py       # Todos os prompts centralizados
├── strategies/           # Estratégias intercambiáveis
│   └── builtin_strategies.py  # SecurityFirst, PerformanceFirst, etc.
├── parsers/              # Parsing de respostas do LLM
├── utils/                # Utilitários (constantes, métricas, logging)
└── cli/                  # Comandos CLI
    └── base_command.py  # Classe base compartilhada
```

> **Princípios de Design**: Cada arquivo tem uma única responsabilidade, máximo 100 linhas, zero duplicação de código.

---

## 🎯 Os 3 Padrões Explicados

### 🧠 Padrão 1: Reasoning (ReAct)

**O que é?** Análise estruturada em 5 etapas sequenciais, como um desenvolvedor sênior raciocina sobre um problema.

**Fluxo**: Initial Analysis → Security Analysis → Performance Analysis → Correctness Analysis → Recommendations

**Teste:**
```bash
python main.py reasoning --file examples/buggy_code.py
```

**O que você verá:**
- 5 etapas de análise numeradas
- Cada etapa constrói sobre a anterior (contexto encadeado)
- Recomendações finais sintetizadas
- Tempo de execução total

**Ideal para:** Auditar decisões do agente, entender raciocínio completo, educação em IA.

---

### 📚 Padrão 2: Learning (Feedback Loop & Adaptação)

**O que é?** O agente melhora com seu feedback, ajustando estratégias dinamicamente.

**Fluxo**:
1. Seleciona uma estratégia (Security, Performance, ou Completeness)
2. Executa análise com essa estratégia
3. Recebe seu feedback (1-10)
4. Adapta probabilidade de exploração vs. exploração

**Teste:**
```bash
# Com feedback interativo (você avalia cada resultado)
python main.py learning --file examples/buggy_code.py --interactive

# Sem feedback (mais rápido, modo automático)
python main.py learning --file examples/buggy_code.py --no-interactive

# Múltiplas rodadas para ver adaptação
python main.py learning --file examples/security_issues.py --rounds 3
```

**O que você verá:**
- Estratégia selecionada (ex: "SecurityFirstStrategy")
- Análise com essa estratégia
- Taxa de exploração evoluindo
- Aprendizado visível entre rodadas

**Ideal para:** Demonstrar adaptação em tempo real, mostrar evolução de IA.

---

### 📊 Padrão 3: Evaluation (LLM-as-a-Judge)

**O que é?** Outro modelo LLM avalia a qualidade da análise anterior (Judge pattern).

**Fluxo**:
1. Primeiro agente analisa o código
2. Juiz avalia em 4 critérios: Completeness, Accuracy, Clarity, Actionability
3. Coleta métricas (tokens, latência)
4. Mostra histórico agregado

**Teste:**
```bash
# Uma avaliação simples
python main.py evaluation --file examples/buggy_code.py

# Múltiplas avaliações para ver padrões
python main.py evaluation --num-tasks 3

# Comparar contra um resultado esperado (ground truth)
python main.py evaluation --file examples/buggy_code.py --ground-truth "Expected output here"
```

**O que você verá:**
- Análise inicial do código
- Notas do juiz (0-1) em cada critério
- Pontuação geral
- Histórico agregado de avaliações anteriores
- Métricas de execução

**Ideal para:** Garantir qualidade em produção, rastrear métricas over time, validar outputs.

---

## 📋 Referência Completa de Comandos

### Comando: reasoning (Padrão ReAct)
```bash
python main.py reasoning --file ARQUIVO

Opções:
  --file, -f    [OBRIGATÓRIO] Caminho para arquivo Python a analisar
  --help        Mostra ajuda

Exemplos:
  python main.py reasoning --file examples/buggy_code.py
  python main.py reasoning --file examples/security_issues.py
  python main.py reasoning --file src/my_code.py
```

### Comando: learning (Padrão Learning)
```bash
python main.py learning [OPÇÕES]

Opções:
  --file, -f              Arquivo Python a analisar (padrão: exemplo aleatório)
  --interactive, -i       Ativar feedback interativo (padrão: True)
  --no-interactive        Desativar feedback
  --rounds, -r            Número de rodadas (padrão: 1)
  --help                  Mostra ajuda

Exemplos:
  python main.py learning --file examples/buggy_code.py --interactive
  python main.py learning --file examples/buggy_code.py --no-interactive
  python main.py learning --file examples/security_issues.py --rounds 3
  python main.py learning  # Usa exemplo aleatório
```

### Comando: evaluation (Padrão Evaluation)
```bash
python main.py evaluation [OPÇÕES]

Opções:
  --file, -f              Arquivo a avaliar
  --num-tasks, -n         Número de avaliações (padrão: 1)
  --ground-truth, -gt     Resultado esperado para comparação
  --help                  Mostra ajuda

Exemplos:
  python main.py evaluation --file examples/buggy_code.py
  python main.py evaluation --num-tasks 5
  python main.py evaluation --file examples/buggy_code.py --ground-truth "Expected analysis"
```

### Comando: demo-all
```bash
python main.py demo-all

Executa os 3 padrões sequencialmente sobre diferentes exemplos.
Melhor para ver tudo em ação!
```

### Comando: compare
```bash
python main.py compare

Compara os 3 padrões lado-a-lado:
- Tempo de execução
- Recursos utilizados
- Características únicas
```

### Geral
```bash
python main.py --help      # Ajuda geral
python main.py COMANDO --help  # Ajuda de comando específico
```

---

## 🧪 Testando o Projeto

### Teste Rápido (2 minutos)
```bash
# Execute o demo completo
python main.py demo-all

# Ou teste cada padrão isoladamente
python main.py reasoning --file examples/buggy_code.py
python main.py learning --file examples/buggy_code.py --no-interactive
python main.py evaluation --file examples/buggy_code.py
```

### Teste com Feedback Interativo (5 minutos)
```bash
# O agente vai pedir sua opinião
python main.py learning --file examples/buggy_code.py --interactive --rounds 2

# Quando pedir feedback, digite um número de 1-10:
# 1-3 = ruim (força exploração de novas estratégias)
# 4-6 = normal
# 7-10 = ótimo (consolida estratégia atual)
```

### Teste com Múltiplas Avaliações (3 minutos)
```bash
# Avalia o mesmo código 5 vezes, mostrando padrões
python main.py evaluation --num-tasks 5

# Mostra como as pontuações variam entre execuções
# e métricas agregadas
```

---

## 📁 Exemplos Inclusos

O projeto vem com 3 arquivos de exemplo em `examples/`:

```bash
examples/
├── buggy_code.py            # Código com bugs óbvios
├── security_issues.py       # Código com vulnerabilidades
└── performance_issues.py    # Código com ineficiências
```

Use-os para testar:
```bash
python main.py reasoning --file examples/buggy_code.py
python main.py reasoning --file examples/security_issues.py
python main.py reasoning --file examples/performance_issues.py
```

Ou crie seus próprios! Qualquer arquivo `.py` válido funciona.

---

## 🔧 Solução de Problemas

| Erro | Causa | Solução |
|------|-------|---------|
| `GROQ_API_KEY not found` | Falta variável de ambiente | Crie `.env` com sua chave |
| `ModuleNotFoundError: No module named 'groq'` | Dependências não instaladas | Execute `pip install -e .` |
| `File not found: examples/buggy_code.py` | Caminho incorreto | Use caminhos relativos ao projeto |
| `TypeError: expected string` | Arquivo não é Python válido | Verifique sintaxe do arquivo |
| Tempo limite excedido (timeout) | Requisição ao LLM demorou | Tente novamente (rede instável) |
| `API Error: rate_limit_exceeded` | Limite de requisições atingido | Aguarde alguns minutos |

### Modo de Debug

Se encontrar problema, ative logs verbosos:

```bash
# Linux/Mac
export DEBUG=true
python main.py reasoning --file examples/buggy_code.py

# Windows (PowerShell)
$env:DEBUG = "true"
python main.py reasoning --file examples/buggy_code.py
```

---

## 🏗️ Estrutura Interna (Para Curiosos)

### Como os Agentes Funcionam

1. **LLMClient** (`src/clients/llm_client.py`)
   - Wrapper centralizado para chamadas Groq
   - Gerencia tokens, erros, estatísticas
   - Um único ponto de mudança se trocar de LLM

2. **Padrões** (`src/patterns/*/core.py`)
   - Cada padrão tem um `core.py` orquestrador
   - `core.py` = 40-80 linhas, super legível
   - Coordena: LLMClient + Analyzer/Judge + Display

3. **Display** (`src/display/`)
   - Toda visualização isolada da lógica
   - Usa biblioteca `rich` para pretty-printing
   - Fácil adicionar novos displays ou temas

4. **Prompts** (`src/analysis/prompts.py`)
   - Todos os prompts em um lugar
   - Fácil tweakar comportamento
   - Zero prompts espalhados no código

5. **Estratégias** (`src/strategies/`)
   - Padrão Strategy implementado
   - Fácil adicionar novas estratégias
   - Extensível sem modificar agentes

### Fluxo de uma Requisição

```
User Input
    ↓
CLI (main.py)
    ↓
BaseAgent (orquestrador)
    ↓
LLMClient.call()  ← Groq API
    ↓
ResponseParser.extract_json()
    ↓
Display.show_results()
    ↓
Console Output
```

---

## 🎓 Entendendo os Padrões Melhor

### ReAct (Reasoning)
**Leitura recomendada**: "Chain-of-Thought Prompting Elicits Reasoning in Large Language Models"
- Mostra como LLMs raciocinam passo-a-passo
- Aumenta transparência e confiabilidade
- Implementamos com contexto encadeado (cada passo vê anteriores)

### LLM-as-a-Judge (Evaluation)
**Conceito**: Usar um LLM para avaliar saída de outro LLM
- Evita alucinações através de validação
- Critérios explícitos (JSON structure)
- Útil em produção para quality gates

### Feedback Loop & Adaptation (Learning)
**Conceito**: Agent learns from human feedback using exploration/exploitation
- Algoritmo tipo multi-armed bandit
- Taxa de exploração diminui conforme aprende
- Simula evolução contínua de IA

---

## 🚀 Próximos Passos

### Para Curiosos
1. Explore a estrutura em `src/`
2. Leia `arch.md` para detalhes de arquitetura
3. Leia `REFACTORING_SUMMARY.md` para ver princípios aplicados
4. Modifique prompts em `src/analysis/prompts.py`

### Para Desenvolvedores
1. Adicione nova estratégia em `src/strategies/builtin_strategies.py`
2. Crie novo Display em `src/display/meu_display.py`
3. Estenda Judge com critérios novos em `src/patterns/evaluation/judge.py`
4. Teste mudanças localmente antes de commitar

### Para Apresentações
1. Rode `python main.py demo-all` completo
2. Rode `python main.py compare` para ver diferenças
3. Rode `python main.py learning --interactive` para interação ao vivo
4. Personalize exemplos em `examples/`

---

## 📖 Documentação Completa

- **arch.md** - Detalhes de arquitetura e design
- **REFACTORING_SUMMARY.md** - Como o projeto foi refatorado
- **README.md** - Visão geral completa do projeto
- **main.py** - Implementação CLI bem comentada

---

## ❓ Perguntas Frequentes

**P: Qual agente escolher para minha apresentação?**
R: Use `learning --interactive` para mostrar adaptação ao vivo, ou `compare` para mostrar diferenças.

**P: Como adiciono novos exemplos?**
R: Crie arquivo em `examples/` e use: `python main.py reasoning --file examples/meu_arquivo.py`

**P: Os resultados são determinísticos?**
R: Não, há variação porque é LLM. Ajuste `TEMPERATURE` em `src/utils/constants.py` para mais/menos variedade.

**P: Qual modelo LLM é usado?**
R: O projeto usa `openai/gpt-oss-120b` em todas as chamadas para garantir testes precisos focados na metodologia agêntica, não no modelo.

**P: Quanto custa usar o projeto?**
R: A disponibilidade e custo dependem do provedor de API (Groq). Verifique a documentação do seu provedor.

---

## 🎯 Checklist de Setup

- [ ] Chave Groq obtida
- [ ] `.env` criado com `GROQ_API_KEY`
- [ ] `pip install -e .` executado com sucesso
- [ ] `python main.py demo-all` rodou sem erros
- [ ] Explorou os 3 padrões individualmente
- [ ] Testou feedback interativo com `learning --interactive`
- [ ] Entendeu estrutura em `src/`

---

**Pronto! Você já é capaz de usar e estender este projeto. 🎉**

Para dúvidas: veja `arch.md` ou explore o código-fonte bem comentado.

```bash
# Seu primeiro comando:
python main.py demo-all

# Sua primeira exploração:
ls -la src/patterns/*/core.py
```

**Bom aprendizado!** 🚀
