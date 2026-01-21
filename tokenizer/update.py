from tokenizers import Tokenizer

def update_tokenizer(tokenizer_path, new_text_files):
    tokenizer = Tokenizer.from_file(tokenizer_path)
    tokenizer.train(files=new_text_files)
    tokenizer.save(tokenizer_path)
    print("✅ Tokenizer updated with new data")
