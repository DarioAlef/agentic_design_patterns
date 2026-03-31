# ⚡ Quick Start Guide

## 30 segundos para começar

### 1. Configure a API Groq
```bash
cp .env.example .env
# Edite .env e adicione sua chave: GROQ_API_KEY=gsk_...
```

### 2. Instale as dependências
```bash
pip install -e .
# ou com uv: uv sync
```

### 3. Execute uma demo
```bash
python main.py demo-all
```

---

## Comandos Principais

```bash
# Ver ajuda geral
python main.py --help

# Ver ajuda de um comando
python main.py reasoning --help
```

### Demo 1: Reasoning (ReAct)
```bash
# Análise passo-a-passo de código
python main.py reasoning --file examples/buggy_code.py
python main.py reasoning --file examples/security_issues.py
python main.py reasoning --file examples/performance_issues.py
```

### Demo 2: Learning & Adaptation
```bash
# Com feedback interativo (você avalia cada análise)
python main.py learning --file examples/buggy_code.py --interactive

# Sem feedback (mais rápido)
python main.py learning --file examples/buggy_code.py --no-interactive

# Múltiplas rodadas (aprende progressivamente)
python main.py learning --file examples/buggy_code.py --rounds 3
```

### Demo 3: Evaluation & Monitoring
```bash
# Análise com métricas de qualidade
python main.py evaluation

# Um arquivo específico
python main.py evaluation --file examples/security_issues.py

# Múltiplos arquivos
python main.py evaluation --num-tasks 5
```

### Comparação
```bash
# Ver os 3 padrões lado-a-lado
python main.py compare
```

---

## 🎯 O que cada padrão mostra

### 🧠 Reasoning (ReAct)
- Análise estruturada em 5 fases
- Mostra todo o "raciocínio" do agente
- Transparência total
- **Ideal para**: Auditar e entender decisões do agente

### 📚 Learning
- O agente aprende com seu feedback
- Melhora a cada rodada
- Adapta estratégia baseado em sucesso/falha
- **Ideal para**: Demonstrar evolução contínua

### 📊 Evaluation
- Qualidade avaliada por outro modelo
- Métricas quantificáveis (0-1)
- Acompanha progresso
- **Ideal para**: Garantir qualidade em produção

---

## ❓ Troubleshooting

| Problema | Solução |
|----------|---------|
| `GROQ_API_KEY not found` | Crie `.env` com sua chave |
| `Module not found` | Execute `pip install -e .` |
| `File not found` | Use caminhos relativos ao projeto: `examples/buggy_code.py` |
| Resposta muito lenta | Primeira requisição é mais lenta (init). Próximas são rápidas. |

---

## 📖 Documentação Completa

Veja `README.md` para:
- Descrição detalhada dos padrões
- Instalação avançada
- Customização
- Exemplos de saída
- Conceitos educacionais

---

**Pronto! Agora teste: `python main.py demo-all` 🚀**
