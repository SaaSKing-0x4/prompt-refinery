# Example Session 3: "Create a marketing email for my product"

This demonstrates how the Prompt Refinery handles a creative/marketing prompt.

---

## Turn 1 — User submits raw prompt

**User:**
> Create a marketing email for my product.

---

## Turn 2 — Agent responds with clarifying questions

**Prompt Refinery Agent:**

I'd love to help refine that into a prompt that produces a genuinely effective marketing email. Let me ask some important questions first:

1. **What is your product?** Name, category, core value proposition, price point?
   *Per White's "Context Manager" pattern — the AI cannot write compelling copy about an unknown product.*

2. **Who is the target audience for this email?** Demographics, pain points, relationship to your brand (cold lead, existing customer, lapsed customer)?
   *Per White's "Audience Persona" pattern — email copy that converts is hyper-specific about who it's talking to.*

3. **What is the goal of this email?** Product launch announcement? Abandoned cart recovery? Seasonal promotion? Newsletter engagement? Re-engagement campaign?
   *Per Anthropic's "Define Success Criteria" — the email structure changes completely based on the goal.*

4. **What tone do you want?** Professional, playful, urgent, luxurious, minimalist, bold?
   *Per Anthropic's "Be Specific" — tone mismatches kill conversion rates.*

5. **Which LLM will you use to generate the final email?** Claude, GPT-4, etc.?
   *Per Anthropic's "Be Clear and Direct" — model choice affects optimal prompt syntax.*

6. **What format/structure?** Subject line + preview text + body? HTML template? Plain text? How long?
   *Per White's "Output Automater" pattern — specifying deliverable format eliminates guesswork.*

7. **Is there a specific call to action?** "Shop now," "Book a demo," "Use code X for 20% off," "Reply to this email"?
   *Per White's "Recipe Pattern" — effective emails follow known formulas (AIDA, PAS, etc.). Knowing the CTA shapes the whole funnel.*

8. **Any brand guidelines or constraints?** Words to avoid? Required legal disclaimers? Brand voice documentation?
   *Per Anthropic's "Be Specific About Constraints" — brand consistency requires explicit rules.*

9. **Do you have examples of emails you admire?** Or past emails that performed well?
   *Per Anthropic's "Use Examples" — a reference email is the single strongest input for copy generation.*

10. **Should the AI generate multiple subject line options?** A/B testing subject lines is the highest-ROI email optimization.
    *Per White's "Menu Actions" pattern — presenting options lets you pick winners.*

---

## Turn 3 — User answers

**User:**
> 1. "FocusFlow" — a $12/mo app that blocks distracting websites and tracks deep work time. For freelancers and remote workers.
> 2. Freelancers (designers, writers, developers) aged 25–40 who struggle with distraction while working from home. These are warm leads who signed up for a free trial but haven't converted.
> 3. Free trial → paid conversion. Trial ends in 3 days.
> 4. Friendly, slightly urgent, empathetic — not pushy or salesy.
> 5. Claude Sonnet
> 6. Subject line + preview text + email body (plain text with Markdown-style formatting). ~200 words for the body.
> 7. "Start your FocusFlow plan — your trial ends in 3 days" linking to the upgrade page.
> 8. Don't use "limited time offer" — feels spammy. Don't mention competitors. Keep it personal (use {{first_name}} merge tag).
> 9. I like how Todoist and Notion write their emails — warm, helpful, not pushy.
> 10. Yes, give me 3 subject line options!

---

## Turn 4 — Agent delivers the refined prompt

**Prompt Refinery Agent:**

Here is your refined prompt:

```
[PERSONA PATTERN] You are a senior email copywriter specializing in SaaS trial
conversion emails. You write in the style of Todoist and Notion — warm, helpful,
personal, and never pushy. You understand the psychology of freelancers who
struggle with distraction.

[CONTEXT MANAGER]
Product: FocusFlow — a $12/month app that blocks distracting websites and tracks
deep work time.
Target reader: A freelancer (designer, writer, or developer, age 25–40) who
works from home and signed up for a free trial of FocusFlow. Their trial ends in
3 days. They have NOT yet converted to a paid plan.
Goal: Convert this warm lead from free trial to paid subscription.
Merge tag available: {{first_name}}

[TASK] Write a trial-ending conversion email with these components:

1. Three subject line options (A/B test candidates), each under 50 characters.
2. Preview text (under 90 characters) that complements the best subject line.
3. Email body (~200 words) following this structure:
   - Personal greeting using {{first_name}}.
   - Empathetic opening that acknowledges the distraction struggle.
   - Brief reminder of what FocusFlow does and the value they've experienced
     during the trial (reference deep work tracking and site blocking).
   - Friendly urgency: trial ends in 3 days, their data/settings will be saved
     if they upgrade.
   - Clear CTA button text: "Start your FocusFlow plan"
   - Warm sign-off from a real person (e.g., "— Sarah, FocusFlow team").

[OUTPUT FORMAT] Plain text with Markdown formatting:
- Subject lines labeled A, B, C.
- Preview text on its own line.
- Email body with paragraph breaks.

[SEMANTIC FILTER — CONSTRAINTS]
- Do NOT use: "limited time offer," "act now," "don't miss out," or any language
  that feels like a hard sell.
- Do NOT mention competitors by name.
- Do NOT exceed 200 words for the body.
- DO use: empathy, social proof (e.g., "freelancers using FocusFlow average 3.2
  hours of deep work per day"), specificity.

[MENU ACTIONS] Present the 3 subject lines with a brief note on the strategy
behind each (curiosity-based, benefit-based, urgency-based) so the user can
make an informed choice.

[FACT-CHECK LIST] After the email, verify:
- [ ] Body is under 200 words
- [ ] {{first_name}} merge tag is present
- [ ] No banned phrases used
- [ ] CTA text matches specification
- [ ] Three distinct subject line strategies
```

**Rationale:**
- **Persona** → SaaS email copywriter voice produces conversion-optimized copy.
- **Context Manager** → full product/audience/timing context prevents generic output.
- **Menu Actions** → three subject line strategies give the user real choice.
- **Semantic Filter** → explicit banned phrases prevent the "spammy" feel they want to avoid.
- **Fact-Check List** → ensures all constraints are met before delivery.

**Want to adjust?** I can:
- Add a few-shot example (paste a Todoist or Notion email you like)
- Create a follow-up email for day-of-expiration
- Generate an HTML version with inline CSS
