import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification
from nltk.corpus import wordnet as wn

class GlossBERT:

    def __init__(self, model_path):

        self.tokenizer = AutoTokenizer.from_pretrained(model_path)
        self.model = AutoModelForSequenceClassification.from_pretrained(model_path)

        self.model.eval()

    def mark_target(self, sentence, target):

        words = sentence.split()
        marked = []
        used = False

        for w in words:
            if w.lower() == target.lower() and not used:
                marked.append(f"[TGT] {w} [/TGT]")
                used = True
            else:
                marked.append(w)

        return " ".join(marked)

    def predict(self, sentence, word):

        synsets = wn.synsets(word)

        if not synsets:
            return None

        sentence = self.mark_target(sentence, word)

        best = None
        best_score = -1

        for syn in synsets:

            inputs = self.tokenizer(
                sentence,
                syn.definition(),
                return_tensors="pt",
                truncation=True,
                padding=True
            )

            with torch.no_grad():
                logits = self.model(**inputs).logits
                score = torch.softmax(logits, dim=1)[0][1].item()

            if score > best_score:
                best_score = score
                best = syn

        return best.name(), best.definition(), best_score