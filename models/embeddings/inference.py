import torch.nn.functional as F

from torch import Tensor

from .emb_model import model, tokenizer

def average_pool(last_hidden_states: Tensor,
                 attention_mask: Tensor) -> Tensor:
    last_hidden = last_hidden_states.masked_fill(~attention_mask[..., None].bool(), 0.0)
    return last_hidden.sum(dim=1) / attention_mask.sum(dim=1)[..., None]

def get_embedding(text):
    batch_dict = tokenizer(text, max_length=512, padding=True, truncation=True, return_tensors='pt')

    outputs = model(**batch_dict)
    embedding = average_pool(outputs.last_hidden_state, batch_dict['attention_mask'])

    # normalize embeddings
    embedding = F.normalize(embedding, p=2, dim=1)
    return embedding.tolist()[0]
