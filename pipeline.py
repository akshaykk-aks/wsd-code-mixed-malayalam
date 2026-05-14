
from .wsd_engine import GlossBERT
from .ambiguity_detector import detect_ambiguous_words
wsd = GlossBERT("glossbert_full")

def run_pipeline(sentence):

    # 1. handle code-mix
    # sentence = translate_ml_to_en(sentence)

    # 2. detect ambiguous words
    targets = detect_ambiguous_words(sentence)

    results = []

    # 3. WSD
    for word in targets:
        sense = wsd.predict(sentence, word)

        if sense:
            results.append({
                "word": word,
                "sense": sense[0],
                "definition": sense[1],
                "confidence": sense[2]
            })

    return {
        "processed_sentence": sentence,
        "wsd_results": results
    }