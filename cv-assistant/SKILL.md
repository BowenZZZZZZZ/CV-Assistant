---
name: cv-assistant
description: Build and maintain a dated, evidence-backed CV knowledge base; research current role and recruiter-search keywords; identify the distinct CV versions a person needs; collect and integrate user annotations; compare and select a licensed template; generate genuinely tailored role-specific CVs; optimize LinkedIn and BOSS直聘 profiles through an authorized browser session; and compile, render, and quality-check final PDFs. Use when a user wants to create a CV system from existing resumes and files, reconcile personal career facts, decide application directions, improve recruiter-search exposure, annotate a master profile, choose a CV template, produce multiple job-targeted CVs, update all affected versions after facts change, or revise LinkedIn/BOSS直聘 profile content.
---

# CV Assistant

Turn scattered CV files and user corrections into a durable source of truth, then generate independently tailored CV variants and visually verified PDFs.

## Core rules

- Treat the dated CV knowledge base as the factual authority.
- Separate facts, claims, evidence, interpretation, dynamic status and unresolved questions.
- Never infer leadership, impact, publication status, proficiency or employment eligibility beyond evidence.
- Rebuild each role version around its target; never merely replace the headline.
- Maximize truthful information density in readable human language. Integrate search terms into evidence-bearing sentences; never dump or invisibly stuff keywords.
- Preserve previous dated knowledge-base editions.
- Never publish personal data, private repositories or confidential project details without explicit approval.
- Treat improved recruiter response after a wording change as useful observational evidence, not proof of a platform algorithm.

## Workflow

### 1. Inventory the evidence

Locate existing CVs, cover letters, bios, publication lists, project notes, portfolios and user-specified folders. Read the relevant files completely.

Create a source index recording:

- file or URL;
- date and apparent recency;
- facts supported;
- conflicts with other sources;
- confidentiality or publication limits.

Do not start document production until the major factual conflicts are surfaced.

### 2. Research current role language and search keywords

Read references/profile-search-optimization.md. Before designing the knowledge base, generating a new CV/profile version or materially rewriting one, inspect a current sample of relevant job descriptions and recruiter-facing role language. Skip this only when the user explicitly requests a fact-only update or unchanged wording.

Build a compact keyword ledger covering title variants, domain and disease terms, methods/platforms, business or research deliverables, seniority and eligibility language. Map each term to factual evidence and to a natural destination such as headline, summary, experience, project or skills. Prefer recurring vocabulary across several live postings; never add a term that the evidence base cannot support.

### 3. Create the master CV knowledge base

Read references/knowledge-base-schema.md and copy assets/cv-knowledge-base-template.md.

Build a complete dated file named CV_Knowledge_Base_YYYY-MM-DD.md. Include identity and contact channels, timeline, education, employment, projects, outputs, skills with evidence, publications and status, awards, leadership, language, mobility, target directions, exclusions, dynamic checks, evidence index and an annotation section.

For every important claim, record the exact responsibility, method or context, verifiable output, evidence location, public/private status and confidence.

Use scripts/new_cv_kb.py when starting from scratch and scripts/find_latest_kb.py for later updates.

### 4. Define the required CV versions

Read references/version-design.md. Cluster target jobs by the evidence they reward, not only by industry labels.

Propose a version matrix with:

- version name;
- target roles and representative employers;
- first-half-page narrative;
- strongest evidence;
- preferred projects and publications;
- skills and keywords;
- material to weaken or omit;
- dynamic checks before submission.

Prefer the smallest set that produces meaningfully different evidence order. Split a version only when at least two of the summary, top evidence, project selection, publication selection or skills section must change.

Ask the user to confirm the proposed matrix when the choice materially changes the output set. Save the confirmed matrix beside the knowledge base.

### 5. Run the annotation loop

Collect uncertainties in the final section named User Annotations and Open Questions. Make each question concrete and answerable.

When the user finishes annotating:

1. read the entire latest file, especially the annotation section;
2. verify the new information against available evidence;
3. integrate confirmed corrections into the relevant sections;
4. create a new dated edition rather than overwriting the old one;
5. append a fresh empty annotation section.

Do not maintain competing manual edits in several CV files. Propagate changes from the knowledge base.

### 6. Select a template

Read references/template-selection.md.

If the user has not already chosen a template:

1. clarify required language, page count, ATS needs, output format and visual tone;
2. shortlist two to four compatible, legally reusable templates;
3. show representative previews or rendered samples;
4. compare readability, information capacity, ATS safety, multilingual support, toolchain, editability and licence;
5. ask the user to select one.

Use assets/plain-two-page.tex as the offline default. Record third-party template name, source URL, licence and modifications in the output README.

### 7. Generate each version

Read the latest knowledge base and confirmed version matrix before writing.

For every version:

- write a role-specific title and two-to-three-sentence summary;
- place the strongest role evidence in the first half-page;
- use bullets containing problem, exact responsibility, method and verified result or decision;
- combine the role's highest-value truthful keywords with compact evidence so a recruiter and a search system can both understand the same sentence;
- bind skill lists to project evidence;
- label published, submitted, under-review and in-preparation work accurately;
- keep early or weakly relevant experience only when it helps the target role;
- preserve links only when public and useful;
- keep source and rendered output together.

Default to two pages for industry CVs unless the user or local hiring norm requires otherwise. Academic CVs may be longer when requested.

### 8. Compile and inspect

For LaTeX, compile with XeLaTeX-compatible tooling such as tectonic.

Run scripts/check_cv_outputs.sh OUTPUT_DIR RENDER_DIR with the requested page count. Then inspect every rendered page visually.

Fix:

- clipping, overlap or unreadable glyphs;
- visible overfull lines;
- awkward orphaned headings or split bullets;
- inconsistent spacing or typography;
- accidental extra pages;
- placeholder text, unsupported claims and stale status language.

Repeat compile, automated checks and visual inspection after every material change.

### 9. Optimize LinkedIn and BOSS直聘 profiles

Use the platform workflow in references/profile-search-optimization.md. Work only through the user's authorized, already logged-in browser session; do not bypass login, anti-bot controls or visibility restrictions.

1. Capture the current profile text and settings that are in scope, and retain a dated rollback copy.
2. Derive platform-specific wording from the verified knowledge base and current keyword ledger.
3. Show the proposed field-by-field changes before a live edit unless the user has already explicitly authorized those exact edits.
4. Update only the requested fields, save one section at a time and verify the persisted result.
5. Treat job-seeking status, visibility, location, salary, availability and notification settings as separate consequential changes requiring explicit instruction.
6. Record the final public wording and update date in the knowledge base or an adjacent profile snapshot.

For LinkedIn, consider headline, About, Experience, Projects/Publications, Featured and Skills. For BOSS直聘, consider求职期望、个人优势、工作/项目经历、技能标签、教育经历和社交主页. Verify current field limits in the live interface rather than relying on hard-coded limits.

### 10. Publish safely

Stage locally, validate, then copy final sources, PDFs and a concise output README into the user-approved destination.

Delete old formats or assets only when explicitly requested and only after replacements are verified. Preserve unrelated files.

Return direct links to the output folder, knowledge base, version matrix and final CVs.

## Resource routing

- Read references/knowledge-base-schema.md when building or updating the source of truth.
- Read references/version-design.md when proposing or revising CV directions.
- Read references/template-selection.md before choosing or changing design systems.
- Read references/profile-search-optimization.md before keyword research or LinkedIn/BOSS直聘 work.
- Read references/quality-checks.md before final publication.
- Use assets/cv-knowledge-base-template.md and assets/version-matrix-template.md instead of inventing schemas.
- Use assets/plain-two-page.tex when no external template has been selected.
- Run scripts/validate_cv_kb.py before generating CVs.
