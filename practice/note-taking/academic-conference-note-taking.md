---
index: "[Note-taking](practice/note-taking/_index.md)"
tags: [method, obsidian, conference, workflow]
aliases: [conference note-taking, conference workflow, academic conference workflow]
---

# Academic conference note-taking in Obsidian

> [!QUESTION]
> How can a conference become a research input pipeline rather than a pile of disconnected notes?

> [!QUOTE] Core principle
> A conference workflow should convert each event into at least one reusable asset: a concept, a reference, a project link, a contact, a decision, or an action.

## Objectives

The objective is not exhaustive capture. The objective is future scientific value.

Each conference note should support one or more outcomes:

- integrate a concept into the research vault;
- identify a study that belongs in the literature base;
- expose a research question, limitation, or modeling opportunity;
- create a concrete follow-up action;
- strengthen a scientific relationship;
- update the field map that guides future reading and collaboration.

> [!WARNING] Applicability
> This workflow assumes an Obsidian vault with modular research notes, project notes, literature summaries, and contact or meeting notes. It also assumes that the conference schedule is available before the event.

## Failure mode

Two defects usually make conference notes inert.

First, raw notes often lack an intended consumer. A note without a project, question, person, or decision has no reliable re-entry point after the conference.

Second, event types carry different value. Tutorials, keynotes, posters, panels, and conversations differ in redundancy, social access, and half-life.

The workflow therefore starts before the conference. It creates question anchors, target people, and decision slots before capture begins.

## Governing principles

### Scarcity

The scarce material at a conference is not the content that can be downloaded later. The scarce material is tacit knowledge, live disagreement, practical failure modes, and human access.

Capture should therefore prioritize:

- why a speaker chose a method;
- where a method fails in practice;
- which assumptions the field treats as implausible;
- which problem a laboratory cannot yet solve;
- who controls a dataset, implementation, or experimental system.

Avoid transcribing material that already exists in slides, preprints, proceedings, or recorded talks.

### Pre-commitment

Filtering requires a filter. Before the conference, seed five to eight question notes that define what the conference should answer.

Each question note should contain:

```markdown
# Q — {{question}}

## Why this matters

- 

## Current state

- 

## What would update this question

- Method:
- Result:
- Person:
- Dataset:
- Objection:

## Conference links

- 
```

### Decision

Each event note should end in a decision. The decision may be small, but it must be explicit.

Valid decisions include:

- read a study;
- ask a question;
- create an atomic note;
- send a follow-up message;
- test a method;
- add a project risk;
- archive the event as low value.

## Information flow pipeline

Conference activity should move through a fixed pipeline.

| Stage | Timing | Function | Output |
| --- | --- | --- | --- |
| Prepare | Before the event | Define priorities and create capture shells | Schedule map, target list, empty event notes |
| Capture | During each event | Preserve high-signal material without losing attention | Fleeting notes |
| Interpret | Immediately after each event | Convert raw material into understanding | Contribution, assumptions, limits |
| Connect | Same day | Link the event to the vault | Project links, literature links, people links |
| Decide | Same day | Select next actions | Questions, tasks, follow-ups |
| Integrate | After the conference | Move stable material into canonical notes | Atomic notes, literature notes, project updates |
| Act | After integration | Close the loop with people and projects | Emails, meetings, experiments, reading queue |

> [!TIP] Operating rule
> Capture belongs inside the event note. Stable knowledge belongs in the canonical note that owns the concept, method, study, person, or project.

## Capture and knowledge layers

Separate disposable capture from durable knowledge.

| Layer | Function | Lifecycle |
| --- | --- | --- |
| Session notes | Fast capture for talks, posters, panels, tutorials, and meetings | Deleted, archived, or processed after integration |
| Daily syntheses | Same-day field map and action consolidation | Kept as conference records |
| Question notes | Pre-committed anchors for conference input | Revised across events |
| Claim notes | Atomic scientific assertions with assumptions and provenance | Permanent |
| Person notes | Contacts, expertise, shared objects, and follow-up history | Permanent |
| Lead notes | Actionable opportunities with owner and deadline | Closed explicitly |

Session notes should carry enough metadata for later aggregation.

```yaml
type: session
event:
day:
kind: keynote | tutorial | talk | poster | panel | networking
speaker:
affiliation:
relevance: 0-3
questions:
status: raw | swept | processed | archived
```

## Four-layer capture model

Each event note should contain four layers. The layers may remain short, but their separation prevents raw notes from masquerading as knowledge.

### Layer 1: capture

The capture layer records only the material that would be costly to reconstruct later.

Use fragments, not polished prose:

- key claims;
- equations or definitions;
- references;
- surprising results;
- methodological choices;
- objections or questions;
- names of people and laboratories.

Template:

```markdown
## Capture

- Claim:
- Method:
- Result:
- Equation:
- Reference:
- Question:
- Person:
```

When speed matters, use a fixed inline taxonomy:

| Marker | Meaning |
| --- | --- |
| `>>` | load-bearing claim, with stated assumptions |
| `??` | objection, doubt, or question |
| `!!` | connection to a pre-existing question or project |
| `->` | lead: read, implement, contact, test |
| `~` | tacit or social information |

> [!TIP] Live capture rule
> Dense formalism should be photographed or linked when possible. Live attention should be spent on assumptions, objections, connections, and leads.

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

### Layer 3: connections

The connections layer links the event to existing work.

Template:

```markdown
## Connections

- Relevant projects:
- Relevant research notes:
- Relevant literature notes:
- Related people:
- Possible manuscript use:
- Conflict with existing assumptions:
```

### Layer 4: actions

The actions layer converts attention into commitments.

Template:

```markdown
## Actions

- [ ] Ask:
- [ ] Read:
- [ ] Email:
- [ ] Add to project:
- [ ] Create atomic note:
- [ ] Test in model or analysis:
```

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
# {{date}} — {{speaker}} — {{title}}

type: keynote
speaker:
affiliation:
conference:
session:
tags: [conference/keynote]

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
# {{date}} — tutorial — {{topic}}

type: tutorial
instructors:
conference:
materials:
tags: [conference/tutorial]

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
# {{date}} — {{speaker}} — {{title}}

type: talk
speaker:
affiliation:
session:
tags: [conference/talk]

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
# {{date}} — poster — {{presenter}} — {{title}}

type: poster
presenter:
affiliation:
poster-number:
contact:
tags: [conference/poster]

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
# {{date}} — debate — {{topic}}

type: debate
participants:
session:
tags: [conference/debate]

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
# {{date}} — conversation — {{person}}

type: networking
person:
affiliation:
context:
contact:
tags: [conference/person]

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
- [ ] Add missing metadata: event type, speaker, affiliation, session, tags.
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
# {{conference name}}

dates:
location:
website:
tags: [conference]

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

The vault contains four lean templates for use during the event:

| Template | Use |
| --- | --- |
| [_templates/conference/live-session.md](../../utils/templates/conference/live-session.md) | keynotes, tutorials, contributed talks, and panels |
| [_templates/conference/poster-conversation.md](../../utils/templates/conference/poster-conversation.md) | poster interactions |
| [_templates/conference/networking-lead.md](../../utils/templates/conference/networking-lead.md) | follow-up objects created by conversations |
| [_templates/conference/evening-sweep.md](../../utils/templates/conference/evening-sweep.md) | daily processing during the conference |

## Success criteria and anti-patterns

Define success criteria before the conference. Examples:

- three promoted claims modify existing question notes;
- two follow-up messages receive substantive replies;
- one shared object becomes a scheduled call, document, experiment, or code exchange;
- one method or dataset enters an active project plan;
- one final synthesis changes the field map.

Suppress these anti-patterns:

- verbatim transcription;
- live atomic note writing during sessions;
- tag proliferation;
- capture of material already available in proceedings or preprints;
- aesthetic refinement of notes during the event;
- leads without owner, next action, or deadline.
