# Example Session 1: "Write me a blog post about AI"

This demonstrates the full Prompt Refinery workflow: raw prompt → clarifying questions → user answers → refined prompt.

---

## Turn 1 — User submits raw prompt

**User:**
> Write me a blog post about AI.

---

## Turn 2 — Agent responds with clarifying questions (NEVER optimizes yet)

**Prompt Refinery Agent:**

Thanks for sharing your prompt! Before I optimize it, I need to ask some clarifying questions to make sure the refined version produces exactly what you need. Here goes:

1. **Which LLM will run this prompt?** (e.g., Claude, GPT-4, Gemini, a local model?)
   *Per Anthropic's "Be Clear and Direct" — different models respond differently to identical prompts. Specifying the target model lets me tailor syntax and instruction style.*

2. **What specific aspect of AI should the blog post cover?** AI is enormously broad — are you thinking about generative AI, AI in healthcare, AI ethics, AI for beginners, a news recap, future predictions, or something else?
   *Per White's "Semantic Filter" pattern — narrowing the topic prevents the model from producing a generic, unfocused piece.*

3. **Who is your target audience?** Technical developers? Business executives? General public? Students?
   *Per White's "Audience Persona" pattern — tailoring complexity to the end reader dramatically improves relevance.*

4. **What tone and style do you want?** Formal/academic, conversational/casual, persuasive/marketing, educational/tutorial?
   *Per Anthropic's "Be Specific" — tone is one of the most impactful yet most commonly omitted specifications.*

5. **What is the desired length?** 500 words? 1,500 words? 3,000+ words?
   *Per White's "Output Automater" pattern — specifying length prevents the model from either truncating or padding excessively.*

6. **What format/structure should it follow?** Standard blog post (intro → body → conclusion)? Listicle? How-to guide? FAQ? Interview style?
   *Per White's "Template Pattern" — defining structure ensures the output is immediately usable.*

7. **Do you have specific examples of blog posts you admire?** Links or descriptions of the style you're going for would help immensely.
   *Per Anthropic's "Use Examples" — showing ideal output is the strongest prompt-engineering technique.*

8. **Should the AI adopt a specific persona?** (e.g., "Write as a senior AI researcher at Google DeepMind" or "Write as a friendly tech journalist")
   *Per White's "Persona Pattern" — assigning an expert identity channels specialized knowledge and voice.*

9. **Are there things the post should NOT include?** (e.g., no jargon, no specific companies, no code examples, no speculation about AGI)
   *Per Anthropic's "Be Specific About Constraints" — negative constraints are as critical as positive instructions.*

10. **What is the goal of this blog post?** Drive traffic? Educate beginners? Establish thought leadership? Internal team knowledge sharing?
    *Per Anthropic's "Define Success Criteria" — without explicit goals, you cannot evaluate if the output succeeded.*

11. **Does the post need a call to action, links, or SEO keywords?**
    *Per White's "Recipe Pattern" — if there's a known formula (e.g., SEO blog template), providing it as a scaffold produces better results.*

12. **Should the AI think step-by-step (outline first, then write)?**
    *Per White's "Outline Expansion" pattern — generating an outline first produces more coherent long-form content.*

Please answer as many as you can — even brief answers help enormously. Feel free to skip any that don't apply (I'll use sensible defaults).

---

## Turn 3 — User answers

**User:**
> 1. Claude Sonnet
> 2. AI tools that help small businesses save time — practical focus
> 3. Small business owners who aren't technical
> 4. Conversational, friendly, no jargon
> 5. About 1,200 words
> 6. Standard blog post with subheadings
> 7. I like the style of HubSpot's marketing blog
> 8. Write as a small business consultant who uses AI daily
> 9. No code, no deep technical explanations, no hype about AGI
> 10. Drive traffic to my consulting website and establish credibility
> 11. Yes — CTA at the end to book a free consultation. Target keyword: "AI tools for small business"
> 12. Yes, outline first would be great

---

## Turn 4 — Agent delivers the refined prompt

**Prompt Refinery Agent:**

Here is your refined prompt, ready to paste into Claude:

```
[PERSONA PATTERN] You are a practical, friendly small business consultant who
uses AI tools daily in your own workflow and recommends them to clients. You
have 10+ years of experience helping non-technical small business owners adopt
technology. Your tone is conversational, warm, and jargon-free — like explaining
something to a smart friend over coffee.

[CONTEXT MANAGER] The reader is a small business owner (1–50 employees) who has
heard about AI but feels overwhelmed. They want practical, time-saving tools —
not theory. They found this article via Google while searching for "AI tools for
small business."

[TASK — OUTLINE EXPANSION] Write a ~1,200-word blog post titled something like
"5 AI Tools That Save Small Businesses 10+ Hours a Week (No Tech Skills Required)."

First, generate a brief outline with 4–6 subheadings, then expand each section
into 150–250 words.

[OUTPUT FORMAT — TEMPLATE PATTERN] Structure:
- Hook opening paragraph (relatable pain point about being overwhelmed)
- 4–6 subheaded sections, each covering one practical AI tool category
  (e.g., scheduling, email, bookkeeping, customer service, social media, content)
- For each tool category: what it does, one specific example, time saved per week
- Conclusion with key takeaway
- Call to action: "Book a free 15-minute consultation at [YOUR LINK] to find out
  which AI tools fit your business."

[FEW-SHOT STYLE REFERENCE] Match the tone and structure of HubSpot's marketing
blog: short paragraphs, scannable subheadings, benefit-driven language, friendly
second-person ("you") voice.

[SEMANTIC FILTER — CONSTRAINTS]
- Do NOT include: code snippets, API explanations, technical jargon, speculation
  about AGI, or pricing details (prices change too fast).
- Do NOT use hype language ("revolutionary," "game-changing," "disruptive").
- Do NOT mention specific product names that may be outdated — use categories.
- DO include: specific time-saving estimates, relatable small business scenarios.

[SEO — RECIPE PATTERN]
- Target keyword: "AI tools for small business" — include naturally 3–5 times.
- Include a meta description suggestion (under 160 characters).
- Use subheadings that include secondary keywords.

[FACT-CHECK LIST] After writing the post, append a brief "Verification Checklist"
confirming: word count is ~1,200, keyword appears 3–5 times, no jargon is used,
CTA is present, tone is conversational throughout.
```

**Rationale:**
- **Persona Pattern** → channels the "consultant" voice authentically.
- **Audience Persona** → everything is written for non-technical small business owners.
- **Outline Expansion** → outline-first approach ensures coherent structure.
- **Template Pattern** → defined blog structure makes output immediately publishable.
- **Semantic Filter** → explicit exclusions prevent the model from drifting into jargon or hype.
- **Recipe Pattern** → SEO keyword placement follows a specific formula.
- **Fact-Check List** → self-verification catches common issues before you do.

**Want to adjust anything?** I can:
- Add few-shot examples (paste a paragraph from a HubSpot post you like)
- Create a version optimized for GPT-4 instead of Claude
- Add a section on measuring ROI for each tool
