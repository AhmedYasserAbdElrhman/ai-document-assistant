# Week 5 Day 1 — Prompt Comparison

## Document 1 — Bias and limitations

Source: https://huggingface.co/learn/llm-course/en/chapter1/9

- Vague prompt (`Tell me about this document.`): Mentioned the page title in the introduction, then gave a longer explanation with tables and a code example.
- Revised prompt: Returned a title, a short summary, and bullet points under separate headings. It also added an extra closing sentence.
- Takeaway: On this page, naming the three required parts made them easier to find in the response.


## Document 2 — Attention Is All You Need

Source: https://papers.nips.cc/paper/7181-attention-is-all-you-need

- Vague prompt: Returned author and venue details, a BibTeX entry, and a longer technical overview. The captured output ends mid-table.
- Revised prompt: Returned the title, short summary, and key points in the requested format. It also added technical details that were absent from the abstract.
- Takeaway: The revised prompt improved the format, but the response still needed to be checked against the source.