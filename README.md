# Agentic Design Patterns: Educational Demos

Interactive demonstrations of three fundamental design patterns for autonomous agentic systems:

1. **Reasoning Techniques** (ReAct Pattern)
2. **Learning and Adaptation**
3. **Evaluation and Monitoring**

---

## 🎯 Overview

This project showcases how modern LLM-based agents go beyond simple inference to implement structured reasoning, continuous learning, and rigorous quality assessment. Each pattern is demonstrated through practical code analysis examples.

### Pattern Descriptions

#### 1. **Reasoning Techniques (ReAct)**
Implements the ReAct (Reasoning + Acting) pattern where the agent thinks through problems step-by-step:
- **Pensar (Think)**: Generate structured reasoning about the code
- **Usar Ferramenta (Act)**: Select and apply analysis tools
- **Observar (Observe)**: Process results and detect issues
- **Pensar Novamente (Think Again)**: Refine analysis based on findings

**Use Case**: Complex code analysis requiring multiple passes and iterative refinement.

#### 2. **Learning and Adaptation**
The agent learns from user feedback and adapts its strategy over time:
- Receives feedback scores (0-10) on analysis quality
- Adjusts exploration vs. exploitation balance
- Remembers successful strategies
- Improves quality through iterative feedback

**Use Case**: Systems that must improve based on domain-specific feedback.

#### 3. **Evaluation and Monitoring**
Uses another LLM as a "judge" to assess analysis quality:
- Generates code analysis
- Evaluates completeness, accuracy, clarity, actionability
- Tracks metrics over time
- Provides quantifiable quality measures

**Use Case**: Production systems where quality assurance is critical.

---

## 📋 Requirements

- **Python 3.11+**
- **Groq API Key** (free tier available at [console.groq.com](https://console.groq.com))

---

## 🚀 Installation

### 1. Clone the repository
```bash
cd agentic_design_patterns
```

### 2. Create a `.env` file with your Groq API key
```bash
echo "GROQ_API_KEY=your_key_here" > .env
```

### 3. Install dependencies
```bash
pip install -e .
```

Or using `uv` (faster):
```bash
uv sync
```

---

## 📖 Usage

### Quick Start: Run All Demos

```bash
python main.py demo-all
```

This runs all three patterns on the example code and displays results.

### Individual Demos

#### Demo 1: Reasoning Techniques
```bash
# Analyze a single file with step-by-step reasoning
python main.py reasoning --file src/examples/buggy_code.py

# Analyze security issues
python main.py reasoning --file src/examples/security_issues.py

# Analyze performance problems
python main.py reasoning --file src/examples/performance_issues.py
```

#### Demo 2: Learning and Adaptation
```bash
# Interactive mode: provides feedback after each analysis
python main.py learning --file src/examples/buggy_code.py --interactive

# Non-interactive mode: runs without asking for feedback
python main.py learning --file src/examples/buggy_code.py --no-interactive

# Multiple rounds: same file analyzed multiple times with learning
python main.py learning --file src/examples/buggy_code.py --rounds 3
```

#### Demo 3: Evaluation and Monitoring
```bash
# Analyze all examples and show quality metrics
python main.py evaluation

# Analyze a specific file
python main.py evaluation --file src/examples/security_issues.py

# Analyze multiple files
python main.py evaluation --num-tasks 5
```

### Compare Patterns
```bash
# Side-by-side comparison of all three patterns
python main.py compare
```

---

## 📚 Example Files

The `src/examples/` directory contains code samples for analysis:

- **buggy_code.py**: Common bugs (SQL injection, infinite loops, null checks, resource leaks)
- **security_issues.py**: Security vulnerabilities (unsafe pickle, command injection, hardcoded credentials)
- **performance_issues.py**: Performance inefficiencies (O(n²) algorithms, string concatenation, redundant queries)

---

## 🏗️ Project Structure

```
agentic-design-patterns/
├── main.py                          # CLI entry point
├── pyproject.toml                   # Dependencies and project config
├── .env                             # Configuration (GROQ_API_KEY)
├── src/examples/
│   ├── buggy_code.py               # Code with common bugs
│   ├── security_issues.py           # Security vulnerabilities
│   └── performance_issues.py        # Performance problems
├── src/
│   ├── config.py                   # Groq API configuration
│   ├── base_agent.py               # Abstract base class for agents
│   ├── patterns/
│   │   ├── reasoning_agent.py      # ReAct pattern implementation
│   │   ├── learning_agent.py       # Learning & adaptation implementation
│   │   └── evaluation_agent.py     # Evaluation & monitoring implementation
│   └── utils/
│       ├── logger.py               # Structured logging with rich
│       └── metrics.py              # Metrics collection and display
└── data/
    └── DÁRIO-NET.pdf               # Presentation slides
```

---

## 🧠 Understanding the Patterns

### When to Use Each Pattern

| Pattern | When to Use | Benefits |
|---------|------------|----------|
| **Reasoning** | Complex problems requiring step-by-step analysis | Transparency, debuggability, audit trail |
| **Learning** | Iterative systems that improve over time | Adaptation, personalization, better quality |
| **Evaluation** | Production systems requiring quality assurance | Measurable quality, confidence, safety |

### Key Concepts

**ReAct Loop**: Think → Act → Observe → Refine

**Learning Rate**: Exploration (trying new approaches) vs. Exploitation (using known good approaches)

**LLM-as-a-Judge**: Using one LLM to evaluate another's output based on specific criteria

---

## 💡 Customization

### Add Your Own Code

1. **Create a Python file** in `src/examples/` with the code you want analyzed
2. **Run the analysis**:
   ```bash
   python main.py reasoning --file src/examples/my_code.py
   ```

### Modify Agent Behavior

Edit the agent files in `src/patterns/`:

- `reasoning_agent.py`: Add more analysis phases
- `learning_agent.py`: Change strategies or adjustment rates
- `evaluation_agent.py`: Modify evaluation criteria

### Change the LLM Model

Edit `.env`:
```bash
# Default: mixtral-8x7b-32768
# Alternatives: llama2-70b-4096, gemma-7b-it
GROQ_MODEL=gemma-7b-it
```

---

## 📊 Output Example

### Reasoning Agent Output
```
✓ Step 1: Initial Analysis
  └─ Identified 15 variables, 3 functions

✓ Step 2: Security Analysis
  └─ Risk: SQL Injection in query (line 18)

✓ Step 3: Performance Analysis
  └─ Inefficiency: O(n²) algorithm detected

✓ Step 4: Logic Errors
  └─ Bug: Infinite loop (line 42)

✓ Step 5: Recommendations
  └─ Use parameterized queries, add loop condition
```

### Evaluation Agent Output
```
┌─ Code Analysis Evaluation ─┐
│ Completeness: ████████░░ 0.82
│ Accuracy:     ████████░░ 0.78
│ Clarity:      ███████░░░ 0.75
│ Actionability:█████████░ 0.85
│ Overall:      ████████░░ 0.80
└─────────────────────────────┘
```

---

## 🔧 Troubleshooting

**Error: GROQ_API_KEY not found**
- Create a `.env` file in the project root
- Add: `GROQ_API_KEY=your_key_here`

**Error: File not found**
- Use absolute paths or paths relative to the project root
- Example: `python main.py reasoning --file src/examples/buggy_code.py`

**Rate limit errors**
- Groq provides generous free tier limits
- If hit, wait a moment and retry
- Consider running non-interactive demos for faster analysis

**Slow responses**
- The first request may take slightly longer (initialization)
- Subsequent requests are faster
- Use `--quick` flag for demo-all to run faster versions

---

## 🎓 Learning Objectives

After exploring these demos, you'll understand:

✅ How modern agents implement structured reasoning (not just token prediction)

✅ How feedback loops enable continuous improvement

✅ How to measure and ensure quality in non-deterministic LLM outputs

✅ Practical patterns for building production-ready agentic systems

✅ Trade-offs between different agentic design approaches

---

## 📄 License

This project is provided for educational purposes as part of a presentation on agentic design patterns.

---

## 🤝 Contributing

Feel free to extend this project with:
- Additional analysis strategies
- More code examples
- Alternative evaluation criteria
- Integration with other LLM providers

---

## 📧 Questions?

Refer to the presentation slides in `data/DÁRIO-NET.pdf` for more context on the design patterns.

---

**Happy exploring! 🚀**
