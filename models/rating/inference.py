from .rating_model import pipe

def is_negative_comment(text:str)->bool:
    answer = pipe(text)
    rating = int(answer[0]['label'].split()[0])
    if rating < 3.1:
        return True
    else:
        return False
