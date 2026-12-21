"""Print the Markdown scorecard with 'uv run ranking.py'.

With no arguments the script downloads two public checkpoints (~182 MB total).
For offline use, pass a directory containing 'base' and 'cart' checkpoint folders.
Use --scores to see all titles and raw logits on stderr.
"""
# /// script
# requires-python = ">=3.10,<3.14"
# dependencies = ["torch==2.7.1", "transformers==4.51.3"]
# ///
import argparse
import sys
from pathlib import Path

import torch
from transformers import BertForSequenceClassification, BertTokenizerFast

MODELS = [
    ("base", "cross-encoder/ms-marco-MiniLM-L-6-v2",
     "233902d25c440f23af6f7d6e94d2946bac0bee0a"),
    ("cart", "2013khansohail/cartographer-ecommerce-reranker-MiniLM-L6-v2",
     "8224b2e278b90afb6206db35eda3da35864d3671"),
]
# Each row is the initial query, added word, title A, title B.
# A -> B encodes the intended switch in these hand-written examples.
CASES = [
    ("wireless headphones", "stand",
     "Bluetooth Over-Ear Headphones", "Stand for Wireless Headphones"),
    ("kindle paperwhite", "case",
     "Amazon Kindle Paperwhite 16 GB", "Leather Case for Kindle Paperwhite"),
    ("nintendo switch", "case",
     "Nintendo Switch OLED Console", "Carrying Case for Nintendo Switch"),
    ("coffee", "grinder",
     "Whole Bean Coffee, Medium Roast", "Electric Coffee Grinder"),
    ("chess", "board",
     "Wooden Chess Pieces, Set of 32", "Folding Chess Board"),
    ("pencil", "sharpener",
     "No. 2 Graphite Pencils, Pack of 12", "Electric Pencil Sharpener"),
    ("camera", "bag",
     "Mirrorless Digital Camera with 24mm Lens", "Waterproof Camera Bag"),
    ("guitar", "strings",
     "Acoustic Guitar, Natural Finish", "Acoustic Guitar Strings, Set of 6"),
    ("vinyl", "player",
     "Kind of Blue by Miles Davis, Vinyl LP", "Turntable Vinyl Record Player"),
    ("noise cancelling headphones", "case",
     "Sony WH-1000XM5 Over-Ear Bluetooth Headphones",
     "Travel Case for Noise Cancelling Headphones"),
    ("iphone 15", "case",
     "Apple iPhone 15, 128 GB, Black", "Clear Case for iPhone 15"),
    ("gaming laptop", "stand",
     "ASUS ROG Zephyrus 16-inch Gaming Notebook", "Adjustable Gaming Laptop Stand"),
    ("mechanical keyboard", "cover",
     "Keychron K2 Wireless Mechanical Keyboard", "Dust Cover for Mechanical Keyboard"),
    ("airpods pro", "case",
     "Apple AirPods Pro 2 Wireless Earbuds", "Silicone Case for AirPods Pro"),
    ("espresso machine", "cleaner",
     "Breville Barista Express Espresso Machine", "Espresso Machine Cleaner Tablets"),
    ("electric toothbrush", "charger",
     "Oral-B Rechargeable Electric Toothbrush", "USB Charger for Electric Toothbrush"),
    ("running shoes", "laces",
     "Nike Pegasus Road Running Shoes", "Replacement Laces for Running Shoes"),
    ("tennis racket", "cover",
     "Wilson Adult Tennis Racket", "Tennis Racket Cover"),
    ("drum", "sticks",
     "Snare Drum, 14 Inch", "Maple Drum Sticks, One Pair"),
    ("dog", "food",
     "Plush Toy Dog", "Dry Dog Food"),
]


@torch.inference_mode()
def compare(key, repo, revision, local, show_scores):
    if local:
        folder = local / key
        tokenizer = BertTokenizerFast(tokenizer_file=str(folder / "tokenizer.json"))
        model = BertForSequenceClassification.from_pretrained(folder, local_files_only=True)
    else:
        tokenizer = BertTokenizerFast.from_pretrained(repo, revision=revision)
        model = BertForSequenceClassification.from_pretrained(
            repo, revision=revision, use_safetensors=True
        )
    pairs = [(query, title) for term, word, a, b in CASES
             for query in (term, f"{term} {word}") for title in (a, b)]
    batch = tokenizer(pairs, padding=True, truncation=True, max_length=256, return_tensors="pt")
    logits = model.eval()(**batch).logits.reshape(len(CASES), 2, 2)
    if not torch.isfinite(logits).all():
        raise ValueError(f"Non-finite scores from {repo}")
    if show_scores:
        print(repo, file=sys.stderr)
        for (query, title), score in zip(pairs, logits.flatten(), strict=True):
            print(f"{query!r}  {score:.4f}  {title}", file=sys.stderr)
    # Only compare the two title scores for one model and one query. Ties fail.
    def pick(a, b):
        return "A" if a > b else "B" if b > a else "tie"
    return [tuple(pick(*row) for row in case) for case in logits.tolist()]


def scorecard(baseline, cartographer):
    expected = ("A", "B")
    print("Each row shows the first pick before and after adding the **bold** word. "
          "The intended switch is A → B, from the original item to the one named by the extra word.")
    print()
    print("| Search | Baseline | Cartographer |")
    print("| --- | :---: | :---: |")
    for (term, word, _, _), left, right in zip(CASES, baseline, cartographer, strict=True):
        picks = [" → ".join(pair) for pair in (left, right)]
        print(f"| {term} **{word}** | {picks[0]} | {picks[1]} |")
    print(f"| **Both picks matched** | **{baseline.count(expected)}/{len(CASES)}** "
          f"| **{cartographer.count(expected)}/{len(CASES)}** |")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("local", nargs="?", type=Path)
    parser.add_argument("--scores", action="store_true")
    args = parser.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    results = [compare(*model, args.local, args.scores) for model in MODELS]
    scorecard(*results)
    misses = [{term: pair for (term, *_), pair in zip(CASES, picks, strict=True)
               if pair != ("A", "B")} for picks in results]
    if misses != [{"wireless headphones": ("B", "B"), "noise cancelling headphones": ("B", "B")},
                  {"espresso machine": ("A", "A")}]:
        raise RuntimeError("Rankings differ from the README")
