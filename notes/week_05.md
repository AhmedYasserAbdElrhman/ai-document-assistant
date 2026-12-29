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

## Day 3 — Context Construction & Token Budget Management

### Objective

Understand how to construct context, estimate token usage, and validate requests before sending them to an LLM.

### Key Concepts

**Context Construction**

The context sent to the model includes system instructions, few-shot examples, document content, and message formatting overhead. Conversation history also contributes to the context when included.

**Token Budget**

A token budget defines how many tokens are allocated to a request, including the expected input, maximum output, and a safety margin.

```text
Total Reserved Tokens =
    Estimated Input Tokens
    + Reserved Output Tokens
    + Safety Margin
```

**Model Limits**

- Context Window: The maximum combined context capacity supported by the model.
- Maximum Output Tokens: The maximum number of tokens the model can generate.

**Rate Limits**

Rate limits control API usage over specific time periods.

- TPM: Tokens Per Minute.
- TPD: Tokens Per Day.
- RPM: Requests Per Minute.
- RPD: Requests Per Day.

A request can be within the model's context window but still exceed the API rate limits.

### Implementation

Created `groq_config.py` to centralize model configuration, token estimation settings, and the applicable limits.

Created `token_budget.py` with three reusable functions:

- `estimate_input_tokens()` — Estimates the input tokens, including message framing overhead.
- `calculate_reserved_tokens()` — Calculates the total token budget, including output allocation and safety margin.
- `validate_token_budget()` — Validates the request against the configured context window, maximum output tokens, and TPM limit.

Integrated token budget validation into the document extraction flow before calling the Groq API.

Invalid requests raise a local `ValueError` instead of being sent to the API.

### Test Cases

**Test 1 — API-Side Rejection**

Sent an oversized request directly to Groq.

- TPM limit: 8,000.
- Requested tokens: 8,112.
- Result: HTTP 413 — Rate Limit Exceeded.

This demonstrated that a single request can exceed the TPM limit even when it fits within the model's context window.

**Test 2 — Local Rejection**

Repeated the original document content 200 times to simulate an oversized context.

| Metric | Tokens |
|---|---:|
| Estimated Input | 9,252 |
| Reserved Output | 512 |
| Safety Margin | 256 |
| Total Reserved | 10,020 |
| TPM Limit | 8,000 |

Result: Successfully rejected locally with a `ValueError` before reaching the API call.

**Test 3 — Valid Request**

Used the original Photography Workshop Registration document.

| Metric | Estimated / Reserved | Actual |
|---|---:|---:|
| Input Tokens | 297 | 363 |
| Output Tokens | 512 | 184 |
| Safety Margin | 256 | — |
| Total Tokens | 1,065 | 547 |

Result: Validation passed, and the model successfully generated the expected structured response.

### Key Findings

- Estimated token counts may differ from actual API token counts.
- The input estimation underestimated actual usage by 66 tokens in the valid request test.
- A safety margin helps account for estimation differences but does not guarantee exact accuracy.
- Reserved output tokens represent the maximum allowed generation, not actual consumption.
- Model capacity and API rate limits are independent constraints.
- Both valid and oversized requests were successfully tested.

### Why Local Validation Matters

- Prevents unnecessary API calls.
- Reduces avoidable network latency.
- Detects oversized requests early.
- Provides predictable error handling.
- Helps manage token budgets.
- Improves application reliability.

### Current Limitations

The current implementation performs static validation against configured limits.

It does not track remaining TPM, cumulative API usage, or dynamically changing rate limits.

A request that passes local validation may still be rejected by the API.

### Outcome

Implemented and tested a reusable token budget validation mechanism that prevents oversized requests from reaching the LLM API while allowing valid requests to execute normally.

## Day 4 — Define the Response Contract

### Implementation
- Created the DocumentExtraction Pydantic model.
- Defined title as required but nullable.
- Defined summary and key_points as required.
- Enabled strict mode and forbidden extra fields.
- Used model_validate_json() for local response validation.
- Used model_json_schema() to generate the response schema.

### Validation Results
- Nullable title: accepted.
- Missing title: rejected.
- Extra fields: rejected.
- Incorrect field types: rejected.
- Malformed JSON: rejected.
- Type coercion: accepted in lax mode and rejected in strict mode.

### Observations
- The current LLM response is plain text, so JSON validation
  correctly rejects it.
- The generated JSON Schema is not yet sent to Groq.
- Schema-conforming output will be implemented on Day 5.