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


## Day 2 — Few-shot prompting and reusable templates

I tested whether two worked examples helped the model extract a document
title, a short summary, and bulleted key points.

I ran each of the three sample documents twice with the same model,
settings, extraction instructions, and document text. The zero-shot prompt
used the instructions alone. The few-shot prompt added two worked examples.
The test document was sent separately in both runs.

| Sample | What changed with few-shot | Prompt tokens | Completion tokens | Total tokens |
| --- | --- | ---: | ---: | ---: |
| Mobile App Release 2.4 | No clear improvement. Both summaries said “scheduled” where the source said “planned.” | 140 → 369 | 188 → 165 | 328 → 534 (+206) |
| Library Hours Update | Preserved the Monday start date, made the 8 p.m. closing time clear, and avoided implying the drop box was new. | 142 → 370 | 184 → 294 | 326 → 664 (+338) |
| Photography Workshop Registration | Matched the “Short Summary” heading and left out “for hands-on practice,” which the source did not state. | 135 → 363 | 229 → 188 | 364 → 551 (+187) |

In these runs, the examples improved two of the three outputs. All runs
returned the three requested fields. The clearest improvement was in the
library sample, where few-shot preserved a detail that zero-shot missed.
Prompt and total tokens increased for every sample, even though completion
tokens fell for two of them.