# Prompt Refinery

**An interactive prompt-engineering coach that transforms vague prompts into elite-level, production-ready prompts through Socratic clarification.**

Most prompt "optimizers" just rewrite your prompt immediately. Prompt Refinery does something different: it **asks you rigorous clarifying questions first** — grounded in real prompt-engineering research — then builds a structured, annotated prompt tailored to your exact needs.

The result is dramatically better than any one-shot rewrite.

[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://share.streamlit.io/deploy)

---

## How It Works

```
You paste a prompt
       |
       v
Agent asks 8-15 clarifying questions
(each citing a specific prompt-engineering principle)
       |
       v
You answer (multi-turn conversation)
       |
       v
Agent delivers a fully engineered prompt
with pattern annotations and rationale
```

**The core principle:** exhaustive clarification before generation maximizes output quality. This is the workflow used by expert prompt engineers — Prompt Refinery makes it accessible to everyone.

---

## Quick Start

### Option A: Deploy to Streamlit Community Cloud (Free, No Server)

1. Fork this repository on GitHub.
2. Go to [share.streamlit.io](https://share.streamlit.io).
3. Click **"New app"** and select your forked repo.
4. Set the main file path to `app.py`.
5. In **Advanced settings > Secrets**, add your API key:
   ```toml
   ANTHROPIC_API_KEY = "sk-ant-..."
   ```
6. Click **Deploy**. Done.

### Option B: Run Locally

```bash
# Clone the repo
git clone https://github.com/YOUR_USERNAME/prompt-refinery.git
cd prompt-refinery

# Install dependencies
pip install -r requirements.txt

# Set up your API key
cp .env.example .env
# Edit .env and add your key(s)

# Run the app
streamlit run app.py
```

The app opens at `http://localhost:8501`.

---

## Getting API Keys

You only need **one** key. Pick whichever provider you prefer:

| Provider | Get Key | Free Tier? |
|---|---|---|
| **Anthropic (Claude)** | [console.anthropic.com/settings/keys](https://console.anthropic.com/settings/keys) | Free credits for new accounts |
| **OpenAI** | [platform.openai.com/api-keys](https://platform.openai.com/api-keys) | Pay-as-you-go |
| **Groq** | [console.groq.com/keys](https://console.groq.com/keys) | Generous free tier |

Enter your key in the sidebar when you run the app, or put it in `.env` so it loads automatically.

---

## Supported Models

| Provider | Models |
|---|---|
| Anthropic | Claude Opus 4.6, Claude Sonnet 4.5, Claude Haiku 4.5 |
| OpenAI | o3-mini, o3, GPT-4.1, GPT-4.1-mini, GPT-4.1-nano |
| Groq | Llama 3.3 70B, Llama 3.1 8B, Mixtral 8x7B |

Switch providers and models in the sidebar dropdown at any time.

---

## Example Sessions

The `examples/` folder contains three complete walkthroughs showing the full clarification-to-optimization flow:

### Example 1: Vague Blog Post Request

**Raw prompt:** `Write me a blog post about AI.`

The agent asks 12 clarifying questions covering audience, tone, length, SEO, persona, and structure. After answers, it produces a prompt with Persona, Outline Expansion, Semantic Filter, Recipe, and Fact-Check List patterns — ready to paste into any LLM.

See: [`examples/clarification_session_1.md`](examples/clarification_session_1.md)

### Example 2: Underspecified Code Generation

**Raw prompt:** `Help me make a Python script that does data analysis.`

The agent probes for data shape, analysis type, library preferences, output format, and experience level. The refined prompt uses Chain-of-Thought, Context Manager, Template, and Constraint patterns to produce a professional, runnable script.

See: [`examples/clarification_session_2.md`](examples/clarification_session_2.md)

### Example 3: Generic Marketing Email

**Raw prompt:** `Create a marketing email for my product.`

The agent uncovers the product, audience segment, conversion goal, brand voice, and constraints. The refined prompt applies Persona, Menu Actions (A/B subject lines), Semantic Filter (banned phrases), and Fact-Check List patterns.

See: [`examples/clarification_session_3.md`](examples/clarification_session_3.md)

---

## Prompt-Engineering Patterns Used

The agent's knowledge base draws from two canonical sources:

**Jules White's Vanderbilt Coursera Prompt Engineering Patterns:**
Persona, Audience Persona, Flipped Interaction, Chain-of-Thought, ReAct, Few-Shot, Cognitive Verifier, Menu Actions, Fact-Check List, Outline Expansion, Recipe, Output Automater, Semantic Filter, Context Manager, Template, Tail Generation.

**Anthropic's Prompt Engineering Guidelines:**
Be Clear and Direct, Use Examples, Define Success Criteria, Give the Model a Role, Use Structured Output, Think Step by Step, Test and Iterate, Be Specific About Constraints.

Every clarifying question the agent asks explicitly cites which pattern or guideline it's drawing from, so you learn prompt engineering as you use the tool.

---

## Project Structure

```
prompt-refinery/
  app.py                              # Main Streamlit app (single file)
  system_prompt.txt                   # Full system prompt with embedded knowledge base
  requirements.txt                    # Python dependencies
  .env.example                        # API key template
  README.md                           # This file
  LICENSE                             # MIT License
  examples/
    bad_prompt_1.txt                  # Raw vague prompt: blog post
    bad_prompt_2.txt                  # Raw vague prompt: data analysis
    bad_prompt_3.txt                  # Raw vague prompt: marketing email
    clarification_session_1.md        # Full multi-turn example: blog post
    clarification_session_2.md        # Full multi-turn example: data analysis
    clarification_session_3.md        # Full multi-turn example: marketing email
    optimized_prompt_1.txt            # Final engineered prompt: blog post
    optimized_prompt_2.txt            # Final engineered prompt: data analysis
    optimized_prompt_3.txt            # Final engineered prompt: marketing email
```

---

## How to Use the Tool

1. **Open the app** (locally or on Streamlit Cloud).
2. **Select your LLM provider and model** in the sidebar.
3. **Enter your API key** in the sidebar (or pre-load it via `.env`).
4. **Paste any prompt** into the chat input at the bottom.
5. **Answer the clarifying questions.** The agent will ask 8-15 targeted questions, each citing a specific prompt-engineering principle. Answer as many as you can — even brief answers help. Skip any that don't apply.
6. **Receive your refined prompt.** It will be in a code block, ready to copy-paste into any LLM. Pattern annotations show why each section exists.
7. **Iterate if needed.** The agent will offer specific suggestions for further improvement.

---

## Disclaimer

- This is an experimental, open-source tool provided as-is.
- **API costs are borne by the user.** Each conversation makes API calls to your chosen provider. A typical session (2-4 turns) costs roughly $0.01-0.10 depending on the model.
- Your API keys are never stored permanently — they exist only in your browser session or your local `.env` file.
- The prompt-engineering patterns referenced are based on publicly available academic and industry resources.

---

## Contributing

Contributions are welcome! Ideas for improvement:

- Add more prompt-engineering patterns (Tree-of-Thought, Self-Consistency, etc.)
- Support additional LLM providers (Google Gemini, Mistral, etc.)
- Add prompt version history / export
- Add a "pattern library" sidebar for browsing patterns
- Improve the system prompt with more few-shot examples

Please open an issue or pull request.

---

## License

[MIT License](LICENSE) — free for anyone to use, fork, modify, or deploy.
