# Glossary

Definitions for terms used across the course. Entries link back to the notebook where each concept is covered in depth.

---

## A

**Agent**
A system where an LLM drives a loop of reasoning and action — choosing tools, calling APIs, observing results, and deciding next steps autonomously.
→ `06-agentic-patterns/`

**Autoregressive generation**
The process by which an LLM produces text one token at a time, feeding each generated token back as input for the next prediction step.
→ `00-fundamentals/01_how_llms_work.ipynb`

---

## C

**Chain-of-Thought (CoT)**
A prompting technique that asks the model to reason step by step before giving a final answer, improving accuracy on complex tasks.
→ `04-reasoning/01_chain_of_thought.ipynb`

**Constitutional AI**
An alignment approach where the model critiques and revises its own outputs against a set of written principles (a "constitution").
→ `07-safety-and-alignment/04_constitutional_ai.ipynb`

**Context window**
The maximum number of tokens an LLM can process in a single call — system prompt, conversation history, and reply all count toward this limit.
→ `00-fundamentals/02_tokens_and_context_windows.ipynb`

**Critic loop**
A pattern where a second LLM call (the "critic") reviews and scores the first response, allowing iterative self-improvement.
→ `04-reasoning/07_critic_loop.ipynb`

---

## E

**Embedding**
A dense vector representation of a piece of text. Semantically similar texts have vectors that are close together in the embedding space, enabling similarity search.
→ `05-external-data/01_rag.ipynb`

---

## F

**Few-shot prompting**
Providing two or more input–output examples inside the prompt so the model learns the desired pattern from them.
→ `01-single-turn/04_few_shot.ipynb`

**Fine-tuning**
Updating a model's weights on a task-specific dataset. Distinct from prompting, which adapts behaviour at inference time without changing weights.

---

## G

**GraphRAG**
A retrieval strategy that represents documents as a knowledge graph and retrieves by traversing relationships, rather than by vector similarity alone.
→ `05-external-data/04_graphrag.ipynb`

**Grounding**
Anchoring a model's response in retrieved or provided source material so claims can be verified and attributed.
→ `05-external-data/03_citations_and_grounding.ipynb`

**Guardrails**
Checks applied before or after a model call to detect and block unsafe, off-topic, or policy-violating inputs and outputs.
→ `07-safety-and-alignment/03_guardrails.ipynb`

---

## H

**Hallucination**
When a model generates plausible-sounding but factually incorrect or fabricated information.

**Human-in-the-loop**
An agentic pattern where execution pauses at defined checkpoints for a human to review, approve, or correct before proceeding.
→ `06-agentic-patterns/06_human_in_the_loop.ipynb`

**HyDE (Hypothetical Document Embeddings)**
A RAG variant where the model first generates a hypothetical answer, then uses that answer's embedding (instead of the raw query) to search the document store.
→ `05-external-data/02_hyde.ipynb`

---

## I

**In-context learning**
The ability of an LLM to adapt its behaviour based on examples or instructions placed directly in the prompt, without any weight updates.

**Inference**
Running a trained model to generate output. Contrasted with training, which updates model weights.

**Instruction hierarchy**
The precedence order of system prompt > user message > model response when instructions conflict.
→ `00-fundamentals/04_instruction_hierarchy.ipynb`

---

## J

**JSON mode**
An output format where the model is instructed (or constrained) to return valid JSON, enabling reliable downstream parsing.
→ `02-output-control/02_json_mode.ipynb`

---

## L

**Large Language Model (LLM)**
A neural network — typically a transformer — trained on large text corpora to predict the next token. Used for generation, classification, reasoning, and many other tasks.
→ `00-fundamentals/01_how_llms_work.ipynb`

**Least-to-most prompting**
A reasoning technique that breaks a problem into simpler sub-problems, solves them in order from easiest to hardest, and uses each answer as context for the next.
→ `04-reasoning/03_least_to_most.ipynb`

**LLM-as-judge**
Using an LLM to score or rank model outputs against a rubric, enabling scalable automated evaluation.
→ `08-evaluation/03_llm_as_judge.ipynb`

---

## M

**Multi-agent**
A pattern where multiple specialised LLM agents collaborate, with one agent orchestrating others or agents communicating peer-to-peer.
→ `06-agentic-patterns/05_multi_agent.ipynb`

---

## N

**Negative prompting**
Explicitly telling the model what *not* to do, include, or say, to steer it away from unwanted outputs.
→ `01-single-turn/06_negative_prompting.ipynb`

---

## O

**One-shot prompting**
Providing exactly one input–output example in the prompt to demonstrate the desired format or behaviour.
→ `01-single-turn/03_one_shot.ipynb`

---

## P

**Plan-and-solve**
A reasoning strategy that asks the model to first write an explicit plan, then execute it step by step.
→ `04-reasoning/04_plan_and_solve.ipynb`

**Prompt chaining**
Passing the output of one LLM call as the input (or part of the input) to the next, breaking complex tasks into a pipeline of focused steps.
→ `03-multi-turn/04_prompt_chaining.ipynb`

**Prompt injection**
An attack where malicious text in user input or retrieved content attempts to override the system prompt or hijack the model's behaviour.
→ `07-safety-and-alignment/01_prompt_injection.ipynb`

**Prompt template**
A reusable prompt with placeholders (variables) that are filled in at runtime to produce the final prompt string.
→ `02-output-control/04_prompt_templates.ipynb`

---

## R

**RAG (Retrieval-Augmented Generation)**
A pattern that retrieves relevant documents from an external store and includes them in the prompt, giving the model up-to-date or domain-specific knowledge beyond its training data.
→ `05-external-data/01_rag.ipynb`

**ReAct**
A prompting pattern that interleaves **Rea**soning steps and **Act**ions (tool calls), allowing the model to observe results and adjust its plan.
→ `06-agentic-patterns/02_react_agent.ipynb`

**Reflection**
A pattern where the model reviews its own output and iteratively refines it before returning a final answer.
→ `06-agentic-patterns/03_reflection.ipynb`

**Regression testing**
Re-running a fixed set of prompt–expected-output pairs after any change to detect unexpected degradation in model behaviour.
→ `08-evaluation/04_regression_testing.ipynb`

**Role prompting**
Assigning a persona or role to the model in the system prompt (e.g. "You are a senior software engineer") to shape its tone, style, and expertise.
→ `01-single-turn/05_role_prompting.ipynb`

---

## S

**Sampling**
The mechanism by which an LLM picks the next token from its probability distribution. Temperature, top-p, and top-k are the main controls.
→ `00-fundamentals/03_temperature_and_sampling.ipynb`

**Self-consistency**
Generating multiple independent reasoning chains for the same question and taking the majority answer, improving reliability on tasks with a definite answer.
→ `04-reasoning/05_self_consistency.ipynb`

**Step-back prompting**
Asking the model to first answer a more general or abstract question before tackling the specific one, improving reasoning on knowledge-intensive tasks.
→ `04-reasoning/02_step_back_prompting.ipynb`

**Structured output**
Prompting or constraining the model to return output that conforms to a defined schema (e.g. JSON, XML), enabling reliable parsing.
→ `02-output-control/03_structured_output_schemas.ipynb`

**System prompt**
An instruction prepended to a conversation that sets the model's persona, constraints, and task. It takes precedence over user messages.
→ `00-fundamentals/04_instruction_hierarchy.ipynb`, `03-multi-turn/01_system_prompt_design.ipynb`

---

## T

**Temperature**
A parameter (typically 0–1) that scales the probability distribution before sampling. Lower values make output more deterministic; higher values increase diversity.
→ `00-fundamentals/03_temperature_and_sampling.ipynb`

**Token**
The basic unit the model operates on. A token is roughly ¾ of a word in English — common words are one token, rare or long words may be several.
→ `00-fundamentals/02_tokens_and_context_windows.ipynb`

**Tool use**
Giving the model the ability to call external functions or APIs (e.g. search, calculator, database lookup) and incorporate the results into its response.
→ `06-agentic-patterns/01_tool_use.ipynb`

**Tree of Thoughts (ToT)**
A search-based reasoning strategy that generates multiple candidate reasoning paths, evaluates each, and explores the most promising branches.
→ `04-reasoning/06_tree_of_thoughts.ipynb`

---

## Z

**Zero-shot prompting**
Asking the model to perform a task with no examples — relying entirely on its pre-trained knowledge and the instructions in the prompt.
→ `01-single-turn/02_zero_shot.ipynb`
