import tiktoken

text="Hello, how are you doing today?"
tokenizer = tiktoken.encoding_for_model("gpt-4o")
tokens=tokenizer.encode(text)

print("Original text:", text)
print("tokens:", tokens)
print("Number of tokens:", len(tokens))
print("tokens: ", [tokenizer.decode([t]) for t in tokens])
