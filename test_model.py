import ollama

res = ollama.chat(
    model="qwen2.5vl:7b",
    messages=[{
        "role": "user",
        "content": "Read and list any text you see in this image.",
        "images": ["test.jpeg"]
    }]
)
print(res["message"]["content"])