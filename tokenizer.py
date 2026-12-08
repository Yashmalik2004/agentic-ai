import tiktoken

text="Hello,_how_are_you_doing_today?"
tokenizer = tiktoken.encoding_for_model("gpt-4o")
tokens=tokenizer.encode(text)

print("Original text:", text)
print("tokens:", tokens)
print("Number of tokens:", len(tokens))
print("tokens: ", [tokenizer.decode([t]) for t in tokens])
