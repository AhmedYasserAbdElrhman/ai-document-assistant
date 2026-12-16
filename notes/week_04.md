# Week 4 — LLM Fundamentals and First API Calls

## Day 1 — First Groq call

- `scripts/first_call.py` sent `system` and `user` messages and printed the reply and token usage. Keep the API key in `.env` and exclude that file in `.gitignore`.
- Model: `openai/gpt-oss-120b`. Groq lists a **131,072-token context window** and a **65,536-token maximum output**. My exercises capped completions at **512 tokens**. The Day 5 account error reported **8,000 TPM**. [Groq model card](https://console.groq.com/docs/model/openai/gpt-oss-120b)

## Day 2 — Hugging Face sentiment pipeline

- DistilBERT classified sentiment locally. The tokenizer converted text into token IDs, PyTorch ran inference using the weights in `model.safetensors`, and the pipeline returned a label and score. Inference leaves the weights unchanged. [Hugging Face Chapter 1](https://huggingface.co/learn/llm-course/en/chapter1/1)

## Day 3 — Five LLM notes

1. **Tokens** are units of text mapped to numeric IDs.
2. **Context window** is the token budget for instructions, source text, chat history, and the completion.
3. **Temperature** changes how strongly sampling favors likely next tokens.
4. **Generation** repeats next-token prediction. Attention helps the model use relevant context.
5. **Context construction** means sending the task and what the model needs to answer it, such as page text or prior messages.

## Day 4 — Summarize a webpage

- `scripts/summarize_page.py` used `requests` and BeautifulSoup to extract text, then sent it to Groq. The Hugging Face bias page produced a summary that captured the main point.
- The script rejected page text above **4,000 characters** before sending it and capped completions at **512 tokens**.

## Day 5 — Multi-turn chat

- `scripts/chat.py` appends each assistant reply and next user message to the history, then sends the list again. All three calls logged usage, and the third reply identified the agent described in the second.
- The **4,000-character history limit** includes all message text. Before each request, the script stops if the count exceeds the limit. A test limit of **1** blocked the first call at **80 characters**. All three calls ran with the working limit.
- **Pending.** Compare replies to the same prompt at different supported temperatures.

## Day 6 — Evaluation

**Why it matters.** Evaluation is like a regression test for AI behavior. Before running the model, write down what a good answer should do. For example, a webpage summary should capture the main point in one sentence. After changing a prompt or model, rerun the same cases to see what improved and what broke, even when the wording changes.

- Reviewed the five notes above and evaluated five cases. **Three passed:** one-sentence webpage summary, chat follow-up using history, and rejection before the API call when history exceeded the test limit.
- **Two missed a length requirement:** the fast-model answer explained the benefits but ran long, and the story completion continued past a short opening.

