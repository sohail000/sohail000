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
  <img width="100%" alt="Sohail Khan, AI/ML engineer, IIT (ISM) Dhanbad. My name as distilgpt2 reads it: S, oh, ail and Khan joined by its attention threads, with the strongest in emerald. Spindle, the spider from Crawl, walks across it." src="assets/name-web.svg">
</picture>
</a>
</p>

<p>
<a href="https://huggingface.co/2013khansohail"><picture><source media="(prefers-color-scheme: light)" srcset="assets/link-huggingface-light.svg"><img height="24" alt="Hugging Face" src="assets/link-huggingface.svg"></picture></a>&nbsp;
<a href="https://www.linkedin.com/in/sohail-khan2/"><picture><source media="(prefers-color-scheme: light)" srcset="assets/link-linkedin-light.svg"><img height="24" alt="LinkedIn" src="assets/link-linkedin.svg"></picture></a>&nbsp;
<a href="mailto:2013khansohail@gmail.com"><picture><source media="(prefers-color-scheme: light)" srcset="assets/link-email-light.svg"><img height="24" alt="Email" src="assets/link-email.svg"></picture></a>
</p>

<p>
<picture>
  <source media="(prefers-reduced-motion: reduce) and (max-width: 600px) and (prefers-color-scheme: light)" srcset="assets/still/capabilities-mobile-light.svg">
  <source media="(prefers-reduced-motion: reduce) and (max-width: 600px)" srcset="assets/still/capabilities-mobile.svg">
  <source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: light)" srcset="assets/still/capabilities-light.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/still/capabilities.svg">
  <source media="(max-width: 600px) and (prefers-color-scheme: light)" srcset="assets/capabilities-mobile-light.svg">
  <source media="(max-width: 600px)" srcset="assets/capabilities-mobile.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/capabilities-light.svg">
  <img width="100%" alt="At work: a web of the areas I work across, joined where they meet in my work. Agents: LangGraph, AutoGen, CrewAI; LLM apps: Prompt engineering, text-to-SQL, Azure OpenAI, AWS Bedrock, Claude, LangChain; NLP and conversation: spaCy, NLTK, TextBlob, Dialogflow; Data and backend: Python, C/C++, Java, FastAPI, PostgreSQL, MySQL, MongoDB, DynamoDB, Cosmos DB, GraphQL, stream processing; Retrieval and ranking: Cross-encoders, rerankers, Azure AI Search, LlamaIndex; Classification and calibration: Transformers, fine-tuning, calibration, scikit-learn; Computer vision: YOLO, OpenCV; Cloud and deployment: AWS (Lambda, API Gateway, ECS, EC2), Azure (OpenAI, AI Search, AI Vision, Blob), serverless, Docker." src="assets/capabilities.svg">
</picture>
</p>

I design, build and ship ML and GenAI systems end to end: data, fine-tuning, calibration, agents and cloud deployment.

<p>
<picture>
  <source media="(prefers-reduced-motion: reduce) and (max-width: 600px) and (prefers-color-scheme: light)" srcset="assets/still/cartographer-mobile-light.svg">
  <source media="(prefers-reduced-motion: reduce) and (max-width: 600px)" srcset="assets/still/cartographer-mobile.svg">
  <source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: light)" srcset="assets/still/cartographer-light.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/still/cartographer.svg">
  <source media="(max-width: 600px) and (prefers-color-scheme: light)" srcset="assets/cartographer-mobile-light.svg">
  <source media="(max-width: 600px)" srcset="assets/cartographer-mobile.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/cartographer-light.svg">
  <img width="100%" alt="Cartographer. For wireless headphones, the baseline reranker picks the stand and Cartographer picks the headphones. Add stand and both pick the stand. Thread weight shows how strongly each model prefers each title." src="assets/cartographer.svg">
</picture>
</p>

[Cartographer](https://github.com/sohail000/cartographer-reranker) is my fine-tuned product reranker. Thread weight shows how strongly each model prefers each title. On [8,956 held-out Amazon queries](https://huggingface.co/2013khansohail/cartographer-ecommerce-reranker-MiniLM-L6-v2), nDCG@10 rose from 0.7193 to 0.7642.

<details>
<summary><strong>Why the rankings change</strong></summary>

Cartographer puts the headphones first. The baseline, an off-the-shelf open-source reranker, picks the stand, whose title contains the exact search phrase.

Add one word, `stand`, and both models pick **the stand**.

</details>

<details>
<summary>Where Cartographer gets it wrong</summary>

Search for `espresso machine` and both models pick the machine. Add `cleaner` and only the baseline switches to cleaning tablets. Cartographer would sell you another espresso machine.

</details>

<details>
<summary>Full scorecard · 20 paired searches</summary>

I chose the intended answers for these hand-written examples. Some queries, like `chess`, are ambiguous.

Each row shows the first pick before and after adding the **bold** word. The intended switch is A → B, from the original item to the one named by the extra word.

| Search | Baseline | Cartographer |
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
  <img width="100%" alt="Loom. Cutting layer 1, head 8 of distilgpt2 drops the chance of Khan after Sohail from 0.01014% to 0.00078%, and the thread between them thins to match." src="assets/loom.svg">
</picture>
</a>
</p>

[Loom](https://github.com/sohail000/Loom) lets you cut attention heads in your browser. Cutting layer 1, head 8 lowers the chance of *Khan* after *Sohail* by 92%.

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
  <img width="100%" alt="Crawl. Spindle runs with the gait its neural network learned by generation 360. Emerald lines trace its four feet." src="assets/crawl.svg">
</picture>
</a>
</p>

In [Crawl](https://github.com/sohail000/Crawl-ML-SelfLearnRace), Spindle's neural network evolved for 360 generations until it learned to run. It's the spider walking across my name at the top.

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
  <img width="100%" alt="img2vector. The S of Sohail as pixels, then traced into SVG paths." src="assets/img2vector.svg">
</picture>
</a>
</p>

[img2vector](https://github.com/sohail000/img2vector) picks tracing settings for photos, diagrams and line art, then turns pixels into SVG paths. [Get it on PyPI](https://pypi.org/project/img2vector/)

<p>
<picture>
  <source media="(prefers-reduced-motion: reduce) and (max-width: 600px) and (prefers-color-scheme: light)" srcset="assets/still/credentials-mobile-light.svg">
  <source media="(prefers-reduced-motion: reduce) and (max-width: 600px)" srcset="assets/still/credentials-mobile.svg">
  <source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: light)" srcset="assets/still/credentials-light.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/still/credentials.svg">
  <source media="(max-width: 600px) and (prefers-color-scheme: light)" srcset="assets/credentials-mobile-light.svg">
  <source media="(max-width: 600px)" srcset="assets/credentials-mobile.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/credentials-light.svg">
  <img width="100%" alt="Credentials earned, by year. 2023: Azure AI Fundamentals (AI-900) (Microsoft), AWS Certified Cloud Practitioner (AWS); 2024: Azure Data Scientist Associate (DP-100) (Microsoft), Enterprise Search and Conversation Applications (Google Cloud · skill badge); 2025: GitHub Copilot (GH-300) (Microsoft); 2026: Claude Code in Action (Anthropic · course), Claude Certified Architect – Foundations (Anthropic), Codex Solutions Practitioner (OpenAI)." src="assets/credentials.svg">
</picture>
</p>

<sub>Verify: [AI-900](https://www.credly.com/badges/ea42d3b4-99f8-4210-bdfd-59b527a2f151/public_url) · [DP-100](https://learn.microsoft.com/en-us/users/khansohail-0979/credentials/cc44598b0bf9dead) · [Google Cloud skill badge](https://www.credly.com/badges/3ab0d536-dd18-4db2-afb3-c9b48c51d426/public_url) · [Claude Code in Action](https://verify.skilljar.com/c/rq4up5qddpdy) · [Claude Certified Architect](https://verify.skilljar.com/c/j9jzxqha5ht4)</sub>
