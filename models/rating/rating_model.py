from pathlib import Path
from transformers import pipeline, AutoTokenizer, AutoModelForSequenceClassification

BASE_DIR = Path(__file__).resolve().parent
weights_path = BASE_DIR / "weights"

tokenizer = AutoTokenizer.from_pretrained(
    str(weights_path),
    local_files_only=True
)

model = AutoModelForSequenceClassification.from_pretrained(
    str(weights_path),
    local_files_only=True
)

pipe = pipeline("text-classification", model=model, tokenizer=tokenizer)
