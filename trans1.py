from transformers import pipeline

chat = pipeline(
    "text-generation",
    model="Qwen/Qwen3-8B"
)

result = chat("你好")
print(result) 