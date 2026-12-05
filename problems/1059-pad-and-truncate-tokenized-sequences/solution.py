def pad_and_truncate(sequences, pad_token_id, max_length=None):
    if max_length is None:
        if len(sequences) == 0:
            max_length = 0
        else:
            max_length = max([len(i) for i in sequences])
    output = []
    for seq in sequences:
        if len(seq) == max_length: 
            seq_n = seq
        if len(seq) < max_length:
            seq_n = seq
            for i in range(max_length - len(seq)): seq_n.append(pad_token_id)
        else:
            seq_n = seq[:max_length]
        output.append(seq_n)
    return output