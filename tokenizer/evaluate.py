from tokenizers import Tokenizer

def evaluate_tokenizer(tokenizer_path, sentence):
    tokenizer = Tokenizer.from_file(tokenizer_path)
    output = tokenizer.encode(sentence)

    print("Sentence:", sentence)
    print("Tokens:", output.tokens)
    print("Token IDs:", output.ids)
