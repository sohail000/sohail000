<p>
<a href="https://github.com/sohail000/Loom">
<picture>
  <source media="(prefers-reduced-motion: reduce) and (max-width: 600px) and (prefers-color-scheme: light)" srcset="assets/still/name-web-mobile-light.svg">
  <source media="(prefers-reduced-motion: reduce) and (max-width: 600px)" srcset="assets/still/name-web-mobile.svg">
  <source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: light)" srcset="assets/still/name-web-light.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/still/name-web.svg">
  <source media="(max-width: 600px) and (prefers-color-scheme: light)" srcset="assets/name-web-mobile-light.svg">
  <source media="(max-width: 600px)" srcset="assets/name-web-mobile.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/name-web-light.svg">
  <img width="100%" alt="My name, Sohail Khan, read by distilgpt2. The strongest attention connections between the four tokens are emerald." src="assets/name-web.svg">
</picture>
</a>
</p>

**AI/ML Engineer · B.Tech, IIT (ISM) Dhanbad**

I build ML systems at work, and this is what I build on my own time.

[Hugging Face](https://huggingface.co/2013khansohail) · [LinkedIn](https://www.linkedin.com/in/sohail-khan2/) · [Email](mailto:2013khansohail@gmail.com)

## Cartographer

[Cartographer](https://github.com/sohail000/cartographer-reranker) is my open take on a problem I tackle at work, ranking with cross-encoders.

You search for `wireless headphones`. **Which product comes first?**

<p>
<picture>
  <source media="(prefers-reduced-motion: reduce) and (max-width: 600px) and (prefers-color-scheme: light)" srcset="assets/still/cartographer-mobile-light.svg">
  <source media="(prefers-reduced-motion: reduce) and (max-width: 600px)" srcset="assets/still/cartographer-mobile.svg">
  <source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: light)" srcset="assets/still/cartographer-light.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/still/cartographer.svg">
  <source media="(max-width: 600px) and (prefers-color-scheme: light)" srcset="assets/cartographer-mobile-light.svg">
  <source media="(max-width: 600px)" srcset="assets/cartographer-mobile.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/cartographer-light.svg">
  <img width="100%" alt="For wireless headphones, MiniLM picks the stand and Cartographer picks the headphones. Add stand and both models pick the stand." src="assets/cartographer.svg">
</picture>
</p>

<details>
<summary><strong>Why the rankings change</strong></summary>

Cartographer puts the headphones first. The original MiniLM reranker picks the stand, whose title contains the exact search phrase.

Add one word, `stand`, and both models pick **the stand**.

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

## Loom

[Loom](https://github.com/sohail000/Loom) lets you switch off attention heads in your browser. The web at the top traces all 72 heads as distilgpt2 reads my name.

<p>
<a href="https://github.com/sohail000/Loom">
<picture>
  <source media="(prefers-reduced-motion: reduce) and (max-width: 600px) and (prefers-color-scheme: light)" srcset="assets/still/loom-mobile-light.svg">
  <source media="(prefers-reduced-motion: reduce) and (max-width: 600px)" srcset="assets/still/loom-mobile.svg">
  <source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: light)" srcset="assets/still/loom-light.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/still/loom.svg">
  <source media="(max-width: 600px) and (prefers-color-scheme: light)" srcset="assets/loom-mobile-light.svg">
  <source media="(max-width: 600px)" srcset="assets/loom-mobile.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/loom-light.svg">
  <img width="100%" alt="Disabling layer 1, head 8 changes the next-token probability for Khan from 0.01014% to 0.00078% after Sohail." src="assets/loom.svg">
</picture>
</a>
</p>

Each square shows how much the probability of ` Khan` after `Sohail` changed when I switched off one head. Layer 1, head 8 caused the biggest drop.

## Crawl

In [Crawl](https://github.com/sohail000/Crawl-ML-SelfLearnRace), I gave Spindle a body and let its neural network evolve. By generation 360, it had learned to run with one rear foot in the air.

<p>
<a href="https://github.com/sohail000/Crawl-ML-SelfLearnRace">
<picture>
  <source media="(prefers-reduced-motion: reduce) and (max-width: 600px) and (prefers-color-scheme: light)" srcset="assets/still/crawl-mobile-light.svg">
  <source media="(prefers-reduced-motion: reduce) and (max-width: 600px)" srcset="assets/still/crawl-mobile.svg">
  <source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: light)" srcset="assets/still/crawl-light.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/still/crawl.svg">
  <source media="(max-width: 600px) and (prefers-color-scheme: light)" srcset="assets/crawl-mobile-light.svg">
  <source media="(max-width: 600px)" srcset="assets/crawl-mobile.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/crawl-light.svg">
  <img width="100%" alt="Spindle’s learned gait in slow motion. The fading emerald lines trace its four feet." src="assets/crawl.svg">
</picture>
</a>
</p>

## img2vector

[img2vector](https://github.com/sohail000/img2vector) picks tracing settings for photos, diagrams and line art, then turns pixels into SVG paths. [Get it on PyPI](https://pypi.org/project/img2vector/)

<p>
<a href="https://github.com/sohail000/img2vector">
<picture>
  <source media="(prefers-reduced-motion: reduce) and (max-width: 600px) and (prefers-color-scheme: light)" srcset="assets/still/img2vector-mobile-light.svg">
  <source media="(prefers-reduced-motion: reduce) and (max-width: 600px)" srcset="assets/still/img2vector-mobile.svg">
  <source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: light)" srcset="assets/still/img2vector-light.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/still/img2vector.svg">
  <source media="(max-width: 600px) and (prefers-color-scheme: light)" srcset="assets/img2vector-mobile-light.svg">
  <source media="(max-width: 600px)" srcset="assets/img2vector-mobile.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/img2vector-light.svg">
  <img width="100%" alt="An illustration of the S in Sohail as pixels and as a traced SVG outline." src="assets/img2vector.svg">
</picture>
</a>
</p>

## At work

I design, build and ship ML and GenAI systems end to end, from preparing data and fine-tuning models to calibrating predictions, building agents and deploying on Azure and AWS.

**Product classification** · I compared MiniLM, DeBERTa, ModernBERT and GTE cross-encoders on product–category pairs. Calibrating the confidence scores cut false positives at the same coverage.

<p>
<picture>
  <source media="(prefers-reduced-motion: reduce) and (max-width: 600px) and (prefers-color-scheme: light)" srcset="assets/still/classification-mobile-light.svg">
  <source media="(prefers-reduced-motion: reduce) and (max-width: 600px)" srcset="assets/still/classification-mobile.svg">
  <source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: light)" srcset="assets/still/classification-light.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/still/classification.svg">
  <source media="(max-width: 600px) and (prefers-color-scheme: light)" srcset="assets/classification-mobile-light.svg">
  <source media="(max-width: 600px)" srcset="assets/classification-mobile.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/classification-light.svg">
  <img width="100%" alt="A cross-encoder scores each product and category pair. A threshold on calibrated confidence determines automatic acceptance or human review." src="assets/classification.svg">
</picture>
</p>

**Agents** · I build with AutoGen, LangGraph and CrewAI. My IT ticket triage framework uses LangGraph to route incoming tickets to agents and tools.

<p>
<picture>
  <source media="(prefers-reduced-motion: reduce) and (max-width: 600px) and (prefers-color-scheme: light)" srcset="assets/still/triage-mobile-light.svg">
  <source media="(prefers-reduced-motion: reduce) and (max-width: 600px)" srcset="assets/still/triage-mobile.svg">
  <source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: light)" srcset="assets/still/triage-light.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/still/triage.svg">
  <source media="(max-width: 600px) and (prefers-color-scheme: light)" srcset="assets/triage-mobile-light.svg">
  <source media="(max-width: 600px)" srcset="assets/triage-mobile.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/triage-light.svg">
  <img width="100%" alt="A LangGraph router sends a ticket to agents and tools. They resolve it or escalate it for review." src="assets/triage.svg">
</picture>
</p>

**Text to SQL** · I use Azure OpenAI and FastAPI to turn questions into SQL and validate the generated queries.

**Computer vision** · I built a real-time traffic detection system with YOLO and OpenCV.

## What I know

<p>
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: light)" srcset="assets/skills-mobile-light.svg">
  <source media="(max-width: 600px)" srcset="assets/skills-mobile.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/skills-light.svg">
  <img width="100%" alt="GenAI and agents — LangGraph, AutoGen, CrewAI, LangChain, LlamaIndex, prompt engineering, Azure OpenAI, AWS Bedrock, Claude; ML and deep learning — Transformers, cross-encoders and rerankers, fine-tuning, calibration, scikit-learn; NLP and conversational AI — spaCy, NLTK, TextBlob, Dialogflow; Computer vision — YOLO, OpenCV; Cloud — AWS (Lambda, API Gateway, ECS, EC2), Azure (OpenAI, AI Search, AI Vision, Blob), serverless, Docker; Languages, data and backend — Python, C/C++, Java, FastAPI, SQL, PostgreSQL, MySQL, MongoDB, DynamoDB, Cosmos DB, GraphQL, real-time stream processing" src="assets/skills.svg">
</picture>
</p>

## Credentials

| Credential | Issuer | Earned |
| --- | --- | ---: |
| Codex Solutions Practitioner | OpenAI | 2026 |
| [Claude Certified Architect – Foundations](https://verify.skilljar.com/c/j9jzxqha5ht4) | Anthropic | 2026 |
| [Claude Code in Action](https://verify.skilljar.com/c/rq4up5qddpdy) (course) | Anthropic | 2026 |
| GitHub Copilot (GH-300) | Microsoft | 2025 |
| [Azure AI Fundamentals (AI-900)](https://www.credly.com/badges/ea42d3b4-99f8-4210-bdfd-59b527a2f151/public_url) | Microsoft | 2023 |
| [Azure Data Scientist Associate (DP-100)](https://learn.microsoft.com/en-us/users/khansohail-0979/credentials/cc44598b0bf9dead) | Microsoft | 2023 |
| Certified Cloud Practitioner | AWS | — |
