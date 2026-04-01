# 🎯 Os 3 Padrões Agênticos Explicados

## 🧠 Padrão 1: REASONING (ReAct)

### Como Funciona?
```
Código Bugado
    ↓
Passo 1: "Qual é a estrutura deste código?"
    ↓
Passo 2: "Tem vulnerabilidades de SEGURANÇA?"
    ↓
Passo 3: "Tem problemas de PERFORMANCE?"
    ↓
Passo 4: "Tem BUGS LÓGICOS?"
    ↓
Passo 5: "Aqui estão as RECOMENDAÇÕES"
    ↓
Resultado: Análise Completa em 5 Etapas
```

### Características:
- ✅ **Pensa devagar, passo a passo** (como um desenvolvedor experiente)
- ✅ **Cada passo vê os anteriores** (contexto encadeado)
- ✅ **Muito detalhado e transparente**
- ⏱️ **Mais lento** (5 chamadas à IA)
- 📊 **Melhor para educação e entendimento**

### Resultado:
```
Step 1: Análise Inicial
  ├─ O que o código faz
  ├─ Componentes identificados
  └─ Observações gerais

Step 2: Análise de Segurança
  ├─ SQL Injection → CRÍTICO
  ├─ Comando Injection → CRÍTICO
  └─ Path Traversal → CRÍTICO

Step 3: Análise de Performance
  ├─ Loop infinito → lento
  ├─ Conexão repetida → overhead
  └─ String concat ineficiente → O(n²)

Step 4: Análise de Correção
  ├─ Division by zero
  ├─ Resource leak
  └─ Type confusion

Step 5: Recomendações
  ├─ Fix 1: Use parameterized queries
  ├─ Fix 2: Increment loop variable
  └─ Fix 3: Use connection pooling
```

---

## 📚 Padrão 2: LEARNING (Aprendizado com Feedback)

### Como Funciona?
```
Código Bugado
    ↓
Sistema escolhe ESTRATÉGIA:
  • Segurança em Primeiro Lugar
  • Performance em Primeiro Lugar
  • Completude (balanceada)
    ↓
Executa análise COM ESSA ESTRATÉGIA
    ↓
[Se fosse interativo, pediria feedback 1-10]
    ↓
Aprende para próxima vez
```

### Características:
- 🎯 **Escolhe uma estratégia (foco específico)**
- 📈 **Adapta com feedback do usuário**
- ⚡ **Mais rápido** (1 chamada à IA)
- 🧠 **Aprende progressivamente**
- 📊 **Melhor para demonstrar evolução**

### Estratégias Disponíveis:

#### 1. Segurança em Primeiro Lugar
```
Foco: Vulnerabilidades, ataques, riscos
Encontra: SQL Injection, Command Injection, etc.
```

#### 2. Performance em Primeiro Lugar
```
Foco: Lentidão, ineficiência, gargalos
Encontra: O(n²), memory leaks, loops desnecessários
```

#### 3. Completude
```
Foco: Tudo igualmente (segurança + performance + bugs)
Encontra: Mix de tudo
```

### Como Aprende?
```
Rodada 1:
  → Escolhe estratégia aleatória: "Performance em Primeiro Lugar"
  → Faz análise focada em performance
  → Você dá nota: 8/10 (BOM!)
  → Aprende: "Essa estratégia é boa para este tipo de código"

Rodada 2:
  → Exploration Rate: 60% (ainda testa outras)
  → 60% chance de testar nova estratégia
  → 40% chance de usar a boa (Performance)

Rodada 3:
  → Se feedback continuar bom, converge para Performance
  → Exploration Rate diminui
  → Cada vez mais confiante nessa escolha
```

---

## 📊 Padrão 3: EVALUATION (Avaliação com Juiz)

### Como Funciona?
```
Programa A: CodeAnalyzer
    ↓
Faz análise rápida do código
    ↓
Resultado: "Achei X vulnerabilidades"
    ↓
Programa B: LLMJudge (Juiz)
    ↓
Avalia: "Será que Programa A fez bom trabalho?"
    ↓
Dá 4 notas (0-10):
  • Completude: Viu todos os problemas?
  • Precisão: Os problemas encontrados estão corretos?
  • Clareza: Explicação é clara?
  • Acionabilidade: Soluções são úteis?
    ↓
Resultado: Score final (média das 4 notas)
```

### Características:
- 🏆 **Um juiz verifica a qualidade**
- 📈 **Métricas quantificáveis (0-100%)**
- ✅ **Garante qualidade**
- ⏱️ **Moderadamente rápido** (2 chamadas à IA)
- 📊 **Ideal para produção/garantia de qualidade**

### O que o Juiz Avalia?

#### 1. Completude
```
❓ Pergunta: "Encontrou TODOS os problemas?"
✅ Bom (90%): Encontrou 9 de 10 bugs
❌ Ruim (30%): Encontrou só 3 de 10 bugs
```

#### 2. Precisão
```
❓ Pergunta: "Tudo que achou estava CORRETO?"
✅ Bom (95%): 19 de 20 achados corretos
❌ Ruim (40%): Muitos falsos positivos
```

#### 3. Clareza
```
❓ Pergunta: "Explicação é CLARA?"
✅ Bom (85%): Fácil entender
❌ Ruim (50%): Confuso, mal estruturado
```

#### 4. Acionabilidade
```
❓ Pergunta: "As soluções são PRÁTICAS?"
✅ Bom (90%): Posso implementar agora
❌ Ruim (40%): Vago, não sei como fazer
```

---

## 🎬 Comparação Rápida

| Aspecto | ReAct (Reasoning) | Learning | Evaluation |
|---------|-------------------|----------|------------|
| **Velocidade** | 🐢 Lento | ⚡ Rápido | 🚶 Médio |
| **Detalhes** | 📚 Muitos | 📄 Normal | 📊 Métricas |
| **Número de IAs** | 1 | 1 | 2 |
| **Aprende?** | ❌ Não | ✅ Sim | ❌ Não |
| **Transparência** | ✅ Alta | ⚠️ Média | 📈 Scores |
| **Melhor para** | Educação | Evolução | Qualidade |
| **Chamadas LLM** | 5️⃣ Cinco | 1️⃣ Uma | 2️⃣ Duas |

---

## 💡 Qual Usar?

### Use ReAct quando:
- 🎓 Quer **entender** como a IA pensa
- 🔍 Quer **máximo de detalhes**
- 📚 É para **educação/apresentação**
- ⏰ Tempo não é crítico

### Use Learning quando:
- 🚀 Quer que o agente **melhore com o tempo**
- 🎯 Tem **preferências específicas** (ex: foco em segurança)
- ⚡ Quer **rápido**
- 🧠 Quer **adaptação contínua**

### Use Evaluation quando:
- ✅ Precisa **garantir qualidade**
- 📊 Quer **métricas quantificáveis**
- 🏢 É para **produção**
- 🔐 Confiabilidade é crítica

---

## 🎯 No Projeto

Quando você roda:
```bash
python main.py demo-all
```

Verá:
1. **DEMO 1**: ReAct analisando buggy_code.py em 5 passos
2. **DEMO 2**: Learning analisando com estratégia escolhida
3. **DEMO 3**: Evaluation com Juiz avaliando a qualidade

Todos em **português do Brasil** 🇧🇷

---

## 🔗 Resumo em Uma Linha

| Padrão | Analogia |
|--------|----------|
| **ReAct** | Desenvolvedor sênior pensando alto, passo a passo |
| **Learning** | Aprendiz que melhora com feedback |
| **Evaluation** | Supervisor verificando qualidade do trabalho |
