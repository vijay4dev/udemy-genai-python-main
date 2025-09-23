import tiktoken

enc = tiktoken.encoding_for_model("gpt-4o")

text = "Hey There! My name is Vijay Banjara"
tokens = enc.encode(text)

print("Tokens", tokens)

# Loop through tokens and decode each one
for i, token in enumerate(tokens):
    print(f"{i}: {enc.decode([token])} -> {token}")


decoded = enc.decode(tokens)
print("Decoded", decoded)