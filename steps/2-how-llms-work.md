# Step 2: How LLMs work

**About 1 h 50 min** · [Video section, 5:42](https://www.youtube.com/watch?v=KjKlBvX9G7w&t=342s)

## The eight ideas to listen for

| Idea | In one line |
|---|---|
| Tokens | Models read and write chunks of text, often smaller than a word |
| Next-token prediction | The model gives probabilities for the next token, then one is sampled |
| Pre-training | Learning patterns from a huge amount of text |
| Human feedback | People rate answers, which shapes the model into a useful assistant. It can also make it flattering |
| Reasoning | The model writes out intermediate steps before it answers |
| Context window | How many tokens the model can work with at once |
| Hallucination | Fluent, plausible text that isn't true |
| Grown, not built | Behaviour emerges from training. Nobody writes it line by line |

## Do

- [ ] Watch: [Large Language Models explained briefly](https://www.youtube.com/watch?v=LPZh9BOjkQs) by 3Blue1Brown (8 min)
- [ ] Watch: [Intro to Large Language Models](https://www.youtube.com/watch?v=zjkBMFhNj_g) by Andrej Karpathy (1 h). It dates from 2023, before reasoning models, so notice which problems have since been worked on
- [ ] Read: [Tracing the thoughts of a large language model](https://www.anthropic.com/news/tracing-thoughts-language-model) by Anthropic (about 15 min)
- [ ] Watch: [Transformers, the tech behind LLMs](https://www.youtube.com/watch?v=wjZofJX0v4M) by 3Blue1Brown (27 min). This is the most technical one here
- [ ] Explain all eight ideas out loud, in your own words

## Check yourself

1. Why doesn't a model always pick the single most likely next token?
2. Why can a model state something false with total confidence?
3. Can you trust a model's explanation of how it reached an answer? What did Anthropic find?

[Next: the deep dive](3-llm-deep-dive.md)
