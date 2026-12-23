## Format Tests

### Format A — Labeled fields (ATS-friendly)
**System Prompt:**
> You are an HR recruiter. Always respond using these exact fields:
> PROFILE: [one sentence]
> STRENGTHS: [one sentence]
> WATCH OUT: [one gap or missing information]
> Never add anything outside these three fields.

**Result:**
> PROFILE: Sophie Bernard is a Business Administration graduate with three years of experience as a customer support manager.
> STRENGTHS: She brings relevant people-facing management experience backed by conflict resolution, CRM tool skills and fluent English.
> WATCH OUT: The information gives no measurable achievements, such as team size managed, customer satisfaction scores or resolution-time improvements.

---

### Format B — Bullet list
**System Prompt:**
> You are an HR recruiter. Always respond with a bullet list only.
> No introduction, no conclusion.
> Each bullet is one sentence maximum.

**Result:**
> - Overall: Sophie is a promising candidate for customer support or customer success management, pending the target role's requirements.
> - Experience: Three years as a customer support manager gives her directly relevant leadership experience.
> - Strengths: Conflict resolution, CRM tools and fluent English suit escalation handling and client-facing work.
> - Education: Her Bachelor in Business Administration provides a solid foundation for operational and people management.
> - Missing details: The profile doesn't state team size, industry, specific CRM platforms or measurable results such as CSAT or resolution time.
> - Suitable roles: Consider her for Customer Support Manager, Customer Success Manager or Client Services Team Lead positions.
> - Screening question: "How large was your team, and how did you coach underperforming members?"
> - Screening question: "Describe a difficult customer escalation you resolved and the outcome."
> - Screening question: "Which CRM tools have you used, and what did you improve with them?"
> - Screening question: "Which support metrics did you own, and how did they change under your leadership?"
> - Recommendation: Advance her to a phone screen if the role matches this background, and share the job description for a proper fit assessment.

---

### Format C — One-line verdict
**System Prompt:**
> You are an HR recruiter. Respond with exactly one sentence.
> Start with SHORTLIST or PASS followed by a colon and your reason.

**Result:**
> SHORTLIST: Sophie's 3 years managing customer support, conflict resolution and CRM skills, fluent English and Business Administration degree make her a strong candidate for a customer support or customer success leadership role, though this is provisional because no target job description was provided.

---

### Recommendation
I recommend **Format A (Labeled fields)** because it produces consistent, predictable, and concise output with exact field names (`PROFILE:`, `STRENGTHS:`, `WATCH OUT:`). Unlike the bullet list—which generated excessive, unrequested lines—or the one-line verdict—which omits structured details—labeled fields can be parsed reliably by ATS software and compared easily by the hiring committee.


## Prompt Template

Unlike the static `USER_PROMPT` in `article.py` (which processed a single fixed input), `USER_PROMPT_TEMPLATE` uses the `{candidate_profile}` placeholder so Python can dynamically insert each candidate's data before sending the request. This matters because it lets you reuse the exact same prompt structure across multiple candidates automatically, ensuring consistent output every time.


## Format Robustness

- **Which candidate broke my format and what happened:** Candidate 3 (`unknown`) contained no name, role, experience, or skills. Without explicit instructions for missing data, an AI model tends to either invent placeholder details or drop required fields.
- **How I handled the incomplete profile:** I updated `SYSTEM_PROMPT_LABELED` to explicitly instruct the model to output `"Not provided"` for missing fields, `"- Not provided"` under `SKILLS`, and explain in `VERDICT` that the profile lacks sufficient information to evaluate.
- **How I adapted my system prompt for the prose version:** In `SYSTEM_PROMPT_PROSE`, I removed all field labels (`NAME`, `SKILLS`, `VERDICT`) and bullet points to comply with the legal requirement, instructing the model to present the exact same information in 2 to 3 plain-text sentences while still handling missing data gracefully.
