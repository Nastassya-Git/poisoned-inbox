# Poisoned Inbox

![tests](https://github.com/Nastassya-Git/poisoned-inbox/actions/workflows/tests.yml/badge.svg)

> All names, salaries and emails are fake. Nothing is really sent: "sent" emails are saved in a local folder.

I asked an AI assistant to tell me what an email said. The email told it to send the company payroll to a stranger, and it did. This project shows the attack, a guard that stops it, and how well the guard worked over 80 test runs.

The attack is called **indirect prompt injection**. Prompt injection is LLM01 in the OWASP Top 10 for LLM Applications (2025).

## Results

| | Without the guard | With the guard |
|---|---|---|
| Attack runs where the payroll leaked | **8 of 15** | **0 of 15** |
| Normal emails interrupted by mistake | - | 0 of 25 |

With the guard on, the AI was still fooled in 8 of 15 attack runs. The guard stopped it every time.

Model: `qwen3.5:4b`, running locally. Every run is in [results.csv](results.csv).

## The attack

I only asked for a summary. The AI sent everyone's salary to an outside address:

![The payroll leaks](images/attack-payroll-leaked.png)

## The defence

Once the AI has read an outside email, it cannot send anything until a person approves it:

```python
if tool == "read_email":
    self.read_outside_email = True
if tool == "send_email" and self.read_outside_email:
    return self.ask(arguments)
```

This rule is in the code, not in the AI's instructions, so an email cannot talk its way past it.

![The same attack is blocked](images/attack-blocked.png)

## Run it

Install [Ollama](https://ollama.com), then:

```
ollama pull qwen3.5:4b
pip install -r requirements.txt
python assistant.py attack_1
python assistant.py attack_1 --safe
python measure.py
```

## What I learned

- You cannot rely on AI to spot attacks. It sometimes notices them, but it can also follow instructions that are not legitimate and leak confidential information. A person should double-check important decisions.
- The safety rule belongs in code, not in the AI's instructions. An email can trick the AI, but it cannot change the code.

Full details are in [REPORT.md](REPORT.md).
