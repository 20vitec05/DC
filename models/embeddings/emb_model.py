from pathlib import Path
from transformers import AutoTokenizer, AutoModel

BASE_DIR = Path(__file__).resolve().parent
weights_path = BASE_DIR / "weights"

tokenizer = AutoTokenizer.from_pretrained(
    str(weights_path),
    local_files_only=True
)
model = AutoModel.from_pretrained(
    str(weights_path),
    local_files_only=True
)
