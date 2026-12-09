from transformers import pipeline

pipe = pipeline(
    "text-generation",
    model="Qwen/Qwen2.5-0.5B-Instruct",
    device="mps",
)

messages = [{"role": "user", "content": "Explain a bond coupon in one sentence."}]
out = pipe(messages, max_new_tokens=60)
print(out[0]["generated_text"][-1]["content"])