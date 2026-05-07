import joblib
from fastapi import APIRouter, Depends
import torch

from models import get_tokenizer, get_classifier, get_label_encoder

import os
os.environ["PYTORCH_ENABLE_MPS_FALLBACK"] = "1"

device = torch.device("cpu")

router = APIRouter()

@router.post("/classify")
def classify(job_text: str,
             tokenizer=Depends(get_tokenizer),
             classifier=Depends(get_classifier),
             label_encoder=Depends(get_label_encoder)
             ):
    encoding = tokenizer(job_text,
                         max_length=512,
                         truncation=True,
                         padding='max_length',
                         return_tensors='pt')
    input_ids = encoding['input_ids'].to(device)
    attention_mask = encoding['attention_mask'].to(device)

    with torch.no_grad():
        outputs = classifier(input_ids, attention_mask=attention_mask)
        predicted_class = torch.argmax(outputs.logits, dim=1).item()
        category = label_encoder.inverse_transform([predicted_class])[0]

    return {"category": category}
