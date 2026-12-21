<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: light)" srcset="assets/name-web-mobile-light.svg">
  <source media="(max-width: 600px)" srcset="assets/name-web-mobile.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/name-web-light.svg">
  <img width="100%" alt="My name, Sohail Khan, read by distilgpt2. Threads connect S, oh, ail and Khan." src="assets/name-web.svg">
</picture>

[Loom](https://github.com/sohail000/Loom) traces all 72 attention heads as distilgpt2 reads my name, with the strongest connections in emerald.

I build ML systems at work. Here’s what I build on my own time.

[Hugging Face](https://huggingface.co/2013khansohail) · [LinkedIn](https://www.linkedin.com/in/sohail-khan2/) · [Email](mailto:2013khansohail@gmail.com)

## Cartographer

I fine-tuned [Cartographer](https://github.com/sohail000/cartographer-reranker) to rank products. You search for `wireless headphones`. **Which product comes first?**

<p>
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: light)" srcset="assets/cartographer-mobile-light.svg">
  <source media="(max-width: 600px)" srcset="assets/cartographer-mobile.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/cartographer-light.svg">
  <img width="100%" alt="A. Bluetooth Over-Ear Headphones. B. Stand for Wireless Headphones." src="assets/cartographer.svg">
</picture>
</p>

<details>
<summary><strong>Reveal the rankings</strong></summary>

**A.** Cartographer puts the headphones first. The original MiniLM reranker picks the stand, whose title contains the exact search phrase.

Add one word, `stand`, and both models pick **B**.

</details>

<details>
<summary>Where Cartographer gets it wrong</summary>

Search for `espresso machine` and both models pick the machine. Add `cleaner` and only MiniLM switches to cleaning tablets. Cartographer would sell you another espresso machine.

</details>

<details>
<summary>Full scorecard · 20 paired searches</summary>

I chose the intended answers for these hand-written examples. Some queries, like `chess`, are ambiguous.

Each row shows the first pick before and after adding the **bold** word. The intended switch is A → B, from the original item to the one named by the extra word.

| Search | MiniLM | Cartographer |
| --- | :---: | :---: |
| wireless headphones **stand** | B → B | A → B |
| kindle paperwhite **case** | A → B | A → B |
| nintendo switch **case** | A → B | A → B |
| coffee **grinder** | A → B | A → B |
| chess **board** | A → B | A → B |
| pencil **sharpener** | A → B | A → B |
| camera **bag** | A → B | A → B |
| guitar **strings** | A → B | A → B |
| vinyl **player** | A → B | A → B |
| noise cancelling headphones **case** | B → B | A → B |
| iphone 15 **case** | A → B | A → B |
| gaming laptop **stand** | A → B | A → B |
| mechanical keyboard **cover** | A → B | A → B |
| airpods pro **case** | A → B | A → B |
| espresso machine **cleaner** | A → B | A → A |
| electric toothbrush **charger** | A → B | A → B |
| running shoes **laces** | A → B | A → B |
| tennis racket **cover** | A → B | A → B |
| drum **sticks** | A → B | A → B |
| dog **food** | A → B | A → B |
| **Both picks matched** | **18/20** | **19/20** |

[See the titles and rerun the test](experiments/ranking.py)

</details>

On [8,956 held-out Amazon shopping queries](https://huggingface.co/2013khansohail/cartographer-ecommerce-reranker-MiniLM-L6-v2), nDCG@10 rose from 0.7193 to 0.7642 with the same 22.7 million parameters.

## Crawl

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: light)" srcset="assets/crawl-mobile-light.svg">
  <source media="(max-width: 600px)" srcset="assets/crawl-mobile.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/crawl-light.svg">
  <img width="100%" alt="Six successive poses of Spindle moving left to right, with each foot’s path traced in emerald." src="assets/crawl.svg">
</picture>

In [Crawl](https://github.com/sohail000/Crawl-ML-SelfLearnRace), I gave Spindle a body and let its neural network evolve. By generation 360, it had learned to run with one rear foot in the air.

## img2vector

[img2vector](https://github.com/sohail000/img2vector) turns raster images into SVGs. It picks tracing settings based on whether it sees a photo, diagram or line drawing. [Get it on PyPI](https://pypi.org/project/img2vector/)

## At work

I fine-tune cross-encoders to match products to categories, then calibrate their scores to decide when a person should review a match.

I build agents with LangGraph, AutoGen and CrewAI, including a system that triages IT tickets. I’ve also built real-time traffic detection with YOLO and OpenCV. I work across Azure and AWS.

---

**Credentials earned** · [AI-900 (2023)](https://www.credly.com/badges/ea42d3b4-99f8-4210-bdfd-59b527a2f151/public_url) · [DP-100 (2023)](https://learn.microsoft.com/en-us/users/khansohail-0979/credentials/cc44598b0bf9dead) · AWS Cloud Practitioner · GitHub Copilot GH-300 (2025) · Codex Solutions Practitioner (2026) · [Claude Certified Architect – Foundations (2026)](https://verify.skilljar.com/c/j9jzxqha5ht4) · [Claude Code in Action (course, 2026)](https://verify.skilljar.com/c/rq4up5qddpdy)
