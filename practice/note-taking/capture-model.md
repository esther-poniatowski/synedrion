---
index: "[Note-taking](../../_index.md)"
tags:
  - method
  - obsidian
  - conference
  - workflow
aliases:
  - conference note-taking
  - conference workflow
  - academic conference workflow
---
 
# Capture model

> [!QUESTION]
> 

Each event note should contain four layers. The layers may remain short, but their separation prevents raw notes from masquerading as knowledge.

### Capture

The capture layer records *only the material that would be costly to reconstruct later*.

Use fragments, not polished prose. When speed matters, use a fixed inline taxonomy:

| Marker | Meaning                                                       |
| ------ | ------------------------------------------------------------- |
| `>>`   | load-bearing claim, with stated assumptions                   |
|        | equations or definitions                                      |
|        | method, procedure, experiment                                 |
| `??`   | objection, doubt, or question                                 |
| `!!`   | connection to a pre-existing question or project              |
| `->`   | lead: read, implement, contact, test                          |
| `@`    | reference                                                     |
| `~`    | tacit or social information, names of people and laboratories |

> [!TIP] Dense formalism should be photographed or linked when possible.

### Layer 2: interpretation

The interpretation layer answers what the event contributed.

Template:

```markdown
## Interpretation

- Central contribution:
- Why it matters:
- Essential assumptions:
- Main limitation:
- Reusable idea:
- Confidence:
```

### Connections

The connections layer links the event to existing work.

- Relevant projects / research notes, with possible manuscript use
- Relevant literature notes
- Related people
- Conflict with existing assumptions

### Layer 4: actions

The actions layer converts attention into commitments.

Actions:

- [ ] Ask:
- [ ] Read:
- [ ] Email:
- [ ] Add to project:
- [ ] Create atomic note:
- [ ] Test in model or analysis:

## Event-specific templates

The templates below can be copied into event notes. Each template keeps the four-layer model but adapts the prompts to the event type.

Before choosing an event, classify it into one of three tiers:

| Tier | Rule |
| --- | --- |
| Central | Attend fully and use the complete protocol |
| Adjacent | Capture the reference, one relevance line, and one possible future use |
| Low value | Skip, leave, or archive after minimal capture |

### Keynote

```markdown
---
aliases:
event:
kind: keynote
speaker:
affiliation:
tags:
---

# {{date}} — {{speaker}} — {{title}}

## Capture

- Field-level claim:
- Conceptual distinction:
- Taxonomy of the field:
- Enumerated open problems:
- Evidence base:
- Open problem:
- Reference:

## Interpretation

- Central thesis:
- Field map update:
- Strongest argument:
- Weakest assumption:
- Relevance to my research:

## Connections

- Related projects:
- Related literature:
- Possible introduction or discussion use:
- People or laboratories to track:

## Actions

- [ ] Follow-up question:
- [ ] Reading:
- [ ] Contact:
- [ ] Vault update:
```

### Tutorial

```markdown
---
aliases:
event:
kind: tutorial
instructors:
materials:
tags:
---

# {{date}} — tutorial — {{topic}}

## Capture

- Core method:
- Required assumptions:
- Lecturer heuristic:
- Practical failure mode:
- Minimal example:
- Implementation detail:
- Failure mode:
- Reference or resource:

## Interpretation

- What this method enables:
- When this method is appropriate:
- When this method fails:
- Prerequisites to learn:

## Connections

- Project that could use this method:
- Existing method note to update:
- Dataset or model to test:
- Code or package to inspect:

## Actions

- [ ] Reproduce example:
- [ ] Create method note:
- [ ] Add package or resource to project notes:
- [ ] Schedule practice block:
```

### Contributed talk

```markdown
---
aliases:
event:
kind: talk
speaker:
affiliation:
tags:
---

# {{date}} — {{speaker}} — {{title}}

## Capture

- Research question:
- Model or experiment:
- Main result:
- First-five-minute triage:
- Key figure:
- Limitation:
- Reference:

## Interpretation

- Central contribution:
- Novelty relative to known work:
- Assumptions:
- Evidence strength:
- Transferable idea:

## Connections

- Relevant project:
- Relevant literature note:
- Possible manuscript role:
- Comparison to my framework:

## Actions

- [ ] Ask speaker:
- [ ] Read study:
- [ ] Add comparison note:
- [ ] Test idea:
```

### Poster

```markdown
---
aliases:
event:
kind: poster
presenter:
affiliation:
poster-number:
contact:
tags:
---

# {{date}} — poster — {{presenter}} — {{title}}

## Capture

- Problem:
- Method:
- Main result:
- What failed:
- Failure condition:
- Technical detail:
- Presenter comment:
- Reference:

## Interpretation

- Why this poster matters:
- What the poster does better than related work:
- What remains unclear:
- Collaboration potential:

## Connections

- Relevant project:
- Related method:
- Related dataset:
- Person link:

## Actions

- [ ] Email presenter:
- [ ] Request manuscript or code:
- [ ] Add person note:
- [ ] Create research opportunity:
```

### Debate or panel

```markdown
---
aliases:
event:
kind: panel
participants:
tags:
---

# {{date}} — debate — {{topic}}

## Capture

- Axis of disagreement:
- Position A:
- Position B:
- Hidden assumption:
- Evidence invoked:
- Unresolved question:

## Interpretation

- Deep disagreement:
- Hidden assumption:
- Field split:
- My provisional position:

## Connections

- Concept note to update:
- Literature cluster:
- Project risk or opportunity:
- Possible framing for manuscript:

## Actions

- [ ] Map positions:
- [ ] Read representative studies:
- [ ] Add open question:
```

### Networking conversation

```markdown
---
aliases:
event:
kind: networking
person:
affiliation:
context:
contact:
tags: [conference/person]
---

# {{date}} — conversation — {{person}}

## Capture

- Their research:
- Shared interest:
- Shared object:
- Useful reference:
- Possible collaboration:
- Personal context:

## Interpretation

- Scientific fit:
- Collaboration fit:
- Follow-up value:
- Boundary or risk:

## Connections

- Person note:
- Related project:
- Related literature:
- Introductions or shared contacts:

## Actions

- [ ] Send follow-up:
- [ ] Share material:
- [ ] Schedule meeting:
- [ ] Add to people graph:
```

## Networking conversion

Networking succeeds when a conversation terminates in a shared object. The shared object can be a question, dataset, implementation, preprint, benchmark, seminar invitation, or proposed test.

Prepare six short prompts before the conference:

| Prompt type | Content |
| --- | --- |
| Offer 1 | A method, implementation, proof technique, benchmark, or review the contact could use |
| Offer 2 | A second concrete contribution |
| Offer 3 | A third concrete contribution |
| Ask 1 | A question, reference, dataset, contact, or feedback request |
| Ask 2 | A second concrete request |
| Ask 3 | A third concrete request |

Follow-up messages should be sent within 24 to 72 hours. Each message should mention a specific technical detail from the conversation and propose one concrete next step.

## Atomic note strategy

Event notes are temporary containers. Atomic notes hold the reusable knowledge extracted from events.

Use an atomic note when a captured item satisfies at least one criterion:

- a concept will recur across multiple talks or projects;
- a method deserves an independent explanation;
- a result changes the interpretation of a project;
- a disagreement reveals a field-level fault line;
- a person or laboratory becomes relevant beyond one conversation;
- an action requires more than a single task checkbox.

Recommended atomic note types:

| Atomic note | Purpose | Canonical destination |
| --- | --- | --- |
| Concept note | Define and relate a scientific concept | `research/definitions/` or a specific research module |
| Method note | Explain a reusable method | `research/methods/` |
| Literature note | Summarize a study | `literature/summaries/` |
| Project opportunity | Evaluate a possible research direction | relevant `projects/<project>/` folder |
| Person note | Track contact, expertise, and follow-up | `people/` or conference folder |
| Field map note | Compare positions, methods, or laboratories | `literature/reviews/` or `research/epistemology/` |

> [!TIP] Extraction rule
> An event note may link to many atomic notes. Each atomic note should define only one durable object.

## Scientific evaluation criteria

Each event should be evaluated along criteria that guide later action.

| Criterion | Question | Possible rating |
| --- | --- | --- |
| Relevance | Does the event touch an active project or manuscript? | high / medium / low |
| Novelty | Does it add a result, method, or framing absent from the vault? | high / medium / low |
| Evidence | Does the evidence support the claim? | strong / partial / weak |
| Assumptions | Are the assumptions compatible with the target project? | compatible / uncertain / incompatible |
| Transferability | Can the idea be reused in another model, analysis, or manuscript? | direct / adapted / none |
| Urgency | Would delay lose an opportunity? | immediate / soon / later |
| Contact value | Does the speaker or attendee merit follow-up? | high / medium / low |

Template:

```markdown
## Evaluation

| Criterion | Rating | Note |
| --- | --- | --- |
| Relevance |  |  |
| Novelty |  |  |
| Evidence |  |  |
| Assumptions |  |  |
| Transferability |  |  |
| Urgency |  |  |
| Contact value |  |  |
```

## Research opportunities note

Maintain one conference-level opportunity note. This note prevents promising ideas from staying buried inside event notes.

Template:

```markdown
# {{conference}} — research opportunities

## Opportunity inbox

| Opportunity | Source event | Project | Required evidence | Next action | Priority |
| --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |

## Developed opportunities

### {{opportunity title}}

- Source:
- Problem:
- Proposed direction:
- Why now:
- Required reading:
- Required data or model:
- Possible collaborator:
- First concrete test:
- Decision deadline:
```

Evaluation rule:

- Promote an opportunity to a project note only after it has a concrete first test.
- Keep speculative ideas in the conference opportunity note until their evidence improves.
- Archive opportunities whose required evidence contradicts the premise.

## People graph

The people graph should encode scientific relevance, not social completeness.

Create or update a person note when a contact satisfies one criterion:

- shared project interest;
- useful expertise;
- possible collaboration;
- important field position;
- introduction pathway to another person;
- follow-up commitment.

Person note template:

```markdown
# {{person}}

affiliation:
role:
email:
website:
met-at:
tags: [person]

## Expertise

- 

## Research interests

- 

## Links

- Conference events:
- Related projects:
- Related literature:
- Related people:

## Interaction log

| Date | Context | Content | Follow-up |
| --- | --- | --- | --- |
|  |  |  |  |

## Follow-up

- [ ] 
```

Relationship labels:

| Link type | Meaning |
| --- | --- |
| `collaboration-candidate` | A joint project is plausible |
| `method-expert` | The person can advise on a method |
| `field-map` | The person helps interpret a field or debate |
| `literature-source` | The person pointed to relevant studies |
| `introduction-path` | The person can connect to another contact |

## Daily synthesis workflow

Daily synthesis should take 20 to 60 minutes. It protects attention during the conference and prevents post-conference backlog.

Checklist:

- [ ] Sweep every event note without fully processing all of them.
- [ ] Add missing metadata: aliases, kind, speaker, affiliation, tags.
- [ ] Mark each event with a relevance rating.
- [ ] Extract action items into the conference action note.
- [ ] Add high-value people to the people graph.
- [ ] Add opportunities to the research opportunities note.
- [ ] Promote at most three items into durable knowledge notes.
- [ ] Select tomorrow's priority events.
- [ ] Write one daily synthesis paragraph.

Daily synthesis template:

```markdown
# {{date}} — daily conference synthesis

## Field map update

- 

## Strongest scientific inputs

- 

## Project links

- 

## People and follow-up

- 

## Tomorrow's priorities

- 

## Open questions

- 
```

## End-of-conference deliverables

The conference is complete only after the following deliverables exist.

| Deliverable | Function |
| --- | --- |
| Conference index | Entry point for all event notes, people, and outputs |
| Research opportunities note | Ranked list of possible directions |
| Action register | Consolidated list of tasks and follow-ups |
| People graph updates | Contact notes and relationship links |
| Literature queue | Studies to read, with source event and priority |
| Field map synthesis | Updated view of methods, debates, and groups |
| Project update notes | Concrete implications for active projects |

End-of-conference checklist:

- [ ] Review every event note.
- [ ] Delete or archive notes with no reusable value.
- [ ] Convert high-value capture into atomic notes.
- [ ] Consolidate duplicate references.
- [ ] Send follow-up emails within one week.
- [ ] Add project-specific implications to project notes.
- [ ] Add selected studies to the reading queue.
- [ ] Write a final synthesis note.

## Temporal cadence

| Time | Required work |
| --- | --- |
| Two weeks before | Seed question notes, build the target people list, rank the program, and freeze the Obsidian setup |
| Each evening | Sweep session notes, promote at most three items, send urgent follow-ups, and update question notes |
| Three days after | Schedule a two-to-three-hour processing block for claims, leads, people, and project updates |
| Two weeks after | Close unanswered leads, archive weak capture, and preserve only durable outputs |

Tool setup should be frozen before the conference starts. Plugin tinkering during the event competes with attention.

## Post-conference integration process

Integration should occur in three passes.

### Pass 1: stabilize

Timing: first two days after the conference.

- Complete missing metadata.
- Fix broken links.
- Consolidate action items.
- Send urgent follow-ups.
- Mark low-value notes for archive.

### Pass 2: extract

Timing: first two weeks after the conference.

- Create concept, method, literature, opportunity, and person notes.
- Link each atomic note back to its source event.
- Move references into the literature queue.
- Transfer concrete project implications into project notes.

### Pass 3: commit

Timing: within one month.

- Decide which opportunities become active project tasks.
- Decide which contacts receive sustained follow-up.
- Decide which methods deserve implementation or testing.
- Close or archive unresolved actions.
- Write the final field map synthesis.

> [!WARNING] Backlog limit
> A conference creates value only when the integration process closes. If the backlog remains open after one month, archive weak notes and preserve only the final synthesis, action register, people graph, and selected atomic notes.

## Recommended Obsidian folder structure

Use a conference folder when the event creates many notes.

```text
conferences/
  2026-conference-name/
    _index.md
    schedule.md
    action-register.md
    research-opportunities.md
    field-map-synthesis.md
    dashboard.md
    daily/
      2026-07-01.md
      2026-07-02.md
    questions/
      q-research-question.md
    events/
      2026-07-01_keynote_speaker-title.md
      2026-07-01_talk_speaker-title.md
      2026-07-01_poster_presenter-title.md
    people/
      person-name.md
    references/
      reading-queue.md
    leads/
      lead-title.md
```

For the Geonexus vault, extracted notes should move into the existing canonical areas:

| Extracted material | Destination |
| --- | --- |
| Concepts | `research/definitions/` or the relevant research module |
| Methods | `research/methods/` |
| Studies | `literature/summaries/` |
| Comparative syntheses | `literature/reviews/` |
| Project implications | `projects/<project>/` |
| Manuscript material | `manuscripts/<manuscript>/` |

## Dashboard queries

If Dataview is available, a conference dashboard can expose unprocessed material.

````markdown
## Raw sessions

```dataview
TABLE day, kind, speaker, relevance
FROM "conferences/{{conference}}/events"
WHERE status = "raw"
SORT day ASC, relevance DESC
```

## Open leads

```dataview
TASK
FROM "conferences/{{conference}}"
WHERE !completed
```
````

## Conference index template

```markdown
---
index:
aliases:
date:
location:
website:
tags: [conference]
---

# {{conference name}}

## Objectives

- 

## Priority questions

- 

## Schedule

| Date | Event | Priority | Note |
| --- | --- | --- | --- |
|  |  |  |  |

## Daily syntheses

- 

## Event notes

- 

## People

- 

## Research opportunities

- 

## Action register

- [ ] 

## Final synthesis

- Field map update:
- Project consequences:
- Follow-up commitments:
- Material to archive:
```

## Minimal during-event workflow

When time is scarce, capture only five fields.

```markdown
## Minimal capture

- Claim:
- Evidence:
- Relevance:
- Question:
- Follow-up:
```

The minimal note is valid only if it receives same-day interpretation. Otherwise, it remains raw memory rather than usable research material.

## Operational templates

The vault contains several lean templates for use during the event:

| Template                                                                       | Use                                                |
| ------------------------------------------------------------------------------ | -------------------------------------------------- |
| [Live-session](../../utils/templates/conference/live-session.md)               | keynotes, tutorials, contributed talks, and panels |
| [Poster-conversation](../../utils/templates/conference/poster-conversation.md) | poster interactions                                |
| [Networking-lead](../../utils/templates/conference/networking-lead.md)         | follow-up objects created by conversations         |
| [Evening-sweep](../../utils/templates/conference/evening-sweep.md)             | daily processing during the conference             |
