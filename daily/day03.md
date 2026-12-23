
# Day 3 – Comparing LLM Models

## Objective
Compare a large Groq model, a smaller Groq model, and a local Ollama model using the same three prompts.

## Models Used

1. Groq Large: openai/gpt-oss-120b
2. Groq Small: openai/gpt-oss-20b
3. Local Ollama: llama3.2:1b

## Response Time Comparison

| Prompt | Groq 120B | Groq 20B | Ollama 1B |
|---|---:|---:|---:|
| Prompt 1 | 1.31 s | 0.91 s | 13.73 s |
| Prompt 2 | 1.22 s | 0.94 s | 7.20 s |
| Prompt 3 | 1.79 s | 0.92 s | 12.83 s |
| Average | 1.44 s | 0.92 s | 11.25 s |

## Quality Ratings (1–5)

| Model | Prompt 1 | Prompt 2 | Prompt 3 | Average |
|---|---:|---:|---:|---:|
| Groq 120B | 5 | 5 | 4 | 4.67 |
| Groq 20B | 5 | 4 | 5 | 4.67 |
| Ollama 1B | 3 | 3 | 4 | 3.33 |

## Observations

- Groq 20B achieved the fastest average response time.
- Groq 120B provided detailed and well-structured answers.
- Ollama 1B ran successfully on my local machine but took longer.
- The local model produced useful answers, although some responses were less precise.
- Response times are from one run and may vary.

## Conclusion

Groq models were faster in this test.
The local Ollama model demonstrated that LLMs can run locally without relying on a cloud API, although performance was slower on my laptop.
