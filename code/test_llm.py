from llm import ask_llm

answer = ask_llm(
    prompt="How do I reset my password?",
    system="You are a support agent. Answer in one short sentence.",
)
print(answer)