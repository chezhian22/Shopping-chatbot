dataset = []

    with open(os.path.join(app.root_path, 'static', 'Documents', 'policy.txt'), 'r', encoding='utf-8') as file:
        raw_text = file.read()
        print(f'Loaded document ({len(raw_text)} characters)')

    EMBEDDING_MODEL = 'nomic-embed-text-v2-moe:latest'
    VECTOR_DB = []


    def split_into_sentences(text):
        """Split text into sentences using regex."""
        sentences = re.split(r'(?<=[.!?])\s+', text.strip())
        return [s.strip() for s in sentences if s.strip()]

    def cosine_similarity(a, b):
        a, b = np.array(a), np.array(b)
        return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

    def get_embedding(text):
        return ollama.embed(model=EMBEDDING_MODEL, input=text)['embeddings'][0]

    def semantic_chunk(sentences, threshold=0.75):
        """
        Group sentences into chunks by comparing adjacent sentence embeddings.
        A new chunk starts when similarity drops below the threshold.
        """
        if not sentences:
            return []

        embeddings = []
        for i, sentence in enumerate(sentences):
            emb = get_embedding(sentence)
            embeddings.append(emb)
            print(f'Embedded sentence {i+1}/{len(sentences)}')

        chunks = []
        current_chunk = [sentences[0]]

        for i in range(1, len(sentences)):
            sim = cosine_similarity(embeddings[i - 1], embeddings[i])
            if sim >= threshold:
                current_chunk.append(sentences[i])
            else:
                chunks.append(' '.join(current_chunk))
                current_chunk = [sentences[i]]

        if current_chunk:
            chunks.append(' '.join(current_chunk))

        return chunks

    def add_chunk_to_database(chunk):
        embedding = get_embedding(chunk)
        VECTOR_DB.append((chunk, embedding))

    sentences = split_into_sentences(raw_text)
    print(f'Split into {len(sentences)} sentences')

    chunks = semantic_chunk(sentences, threshold=0.75)
    print(f'Grouped into {len(chunks)} semantic chunks')

    for i, chunk in enumerate(chunks):
        add_chunk_to_database(chunk)
        print(f'Added chunk {i+1}/{len(chunks)} to the database')