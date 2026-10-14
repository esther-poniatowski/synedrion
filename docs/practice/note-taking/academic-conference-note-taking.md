---
role: procedure
status: deprecated
index: "[Note-taking](docs/practice/note-taking/_index.md)"
aliases: ["Academic conference note-taking in Obsidian", "conference note-taking", "conference workflow", "academic conference workflow"]
tags: []
purpose: "treats a conference as an input pipeline, from raw capture to durable notes, requiring every event to terminate in an explicit decision"
---

# Academic conference note-taking in Obsidian

> [!QUESTION]
> How can a conference become a research input pipeline rather than a pile of disconnected notes?

> [!QUOTE] Core principle
> A conference workflow should convert each event into at least one reusable asset: a concept, a reference, a project link, a contact, a decision, or an action.

> [!NOTE] Applicability
> This workflow assumes an Obsidian vault with modular research notes, project notes, literature summaries, and contact or meeting notes.

## Governing principles

### Failure mode and anti-patterns

Two defects usually make conference notes inert:

- Raw notes often **lack an intended consumer** — a note without a project, question, person, or decision has no reliable re-entry point after the conference.
- Event types (tutorials, keynotes, posters, panels, conversations) are **not differentiated**, although they should carry different value, social access, and half-life.

Suppress these anti-patterns:

- verbatim transcription;
- exhaustive capture including material already available in proceedings or preprints;
- aesthetic refinement of notes during the live event;
- tag proliferation;
- leads without owner, next action, or deadline.

### Target outcomes and success criteria

To provide objective is future scientific value, each conference note should support **one or more outcomes**:

- integrate a concept into the research vault;
- identify a study that belongs in the literature base;
- expose a research question, limitation, or modeling opportunity;
- create a concrete follow-up action;
- strengthen a scientific relationship;
- update the field map that guides future reading and collaboration.

Define success criteria *before the conference*:

- three promoted claims modify existing question notes;
- two follow-up messages receive substantive replies;
- one shared object becomes a scheduled call, document, experiment, or code exchange;
- one method or dataset enters an active project plan;
- one final synthesis changes the field map.

## Information flow pipeline

> [!TIP] The workflow starts *before* the conference.

| Stage     | Timing                       | Function                                                  | Output                                                                                              |
| --------- | ---------------------------- | --------------------------------------------------------- | --------------------------------------------------------------------------------------------------- |
| Prepare   | Before the event             | Define priorities. Create capture shells                  | Questions, schedule map with ranked program, target list of researchers, empty event notes          |
| Capture   | During each event            | Preserve high-signal material without losing attention    | Fleeting notes                                                                                      |
| Interpret | Immediately after each event | Convert raw material into understanding                   | Contributions, assumptions, limits. Promote at most three items that are relevant for the questions |
| Connect   | Same day                     | Link the event to the vault                               | Project links, literature links, people links                                                       |
| Decide    | Same day                     | Select next actions                                       | Questions, tasks, follow-ups                                                                        |
| Act       | After integration            | Close the loop with people and projects                   | Emails, meetings, experiments, reading queue                                                        |
| Integrate | After the conference         | Move stable material into canonical notes                 | Atomic notes, literature notes, project updates                                                     |
| Clean     | Two weeks after              | Close unanswered leads, remove or delete useless material | Archives of weak capture                                                                            |

### Pre-commitment

Before the conference, define question anchors, target people, and decision slots.

Seed 5 to 8 questions that define what the conference should answer. Each question note should contain:

- Question / Goal
- Why this matters
- Current state
- What would update this question: method, result, person, dataset, objection
- Conference links

### Capture

The scarce material at a conference is not the content that can be downloaded later. The scarce material is tacit knowledge, live disagreement, practical failure modes, and human access.

Capture should therefore prioritize:

- why a speaker chose a method;
- where a method fails in practice;
- which assumptions the field treats as implausible;
- which problem a laboratory cannot yet solve;
- who controls a dataset, implementation, or experimental system.

Avoid transcribing material that already exists in slides, preprints, proceedings, or recorded talks.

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

## Output artifacts

> [!TIP] Separate disposable capture from durable knowledge:

| Layer                  | Function                                                     | Lifecycle                                                   |
| ---------------------- | ------------------------------------------------------------ | ----------------------------------------------------------- |
| Event notes            | Fast capture for talks, posters, panels, tutorials, meetings | Temporary: processed, deleted or archived after integration |
| Conference syntheses   | Field map and action consolidation                           | Kept as conference records                                  |
| Question / Goals notes | Pre-committed anchors for conference input                   | Revised across events                                       |
| Lead notes             | Actionable opportunities with owner and deadline             | Closed explicitly                                           |
| Atomic notes           | Reusable knowledge extracted from events                     | Permanent, durable                                          |

### Event notes

Session notes should carry enough metadata for later aggregation.

```yaml
role: session
status: inbox
index:
aliases:
tags:
event:
day:
kind:          # keynote, tutorial, talk, poster, panel, networking, debate, community-event
presenter:
relevance:     # 0 to 3
affiliation:
questions:
```

### Atomic notes

Use an atomic note when a captured item satisfies at least one criterion / purpose:

| Atomic note type     | Criterion / Purpose                                                                                                                     |
| -------------------- | --------------------------------------------------------------------------------------------------------------------------------------- |
| Concept / Claim note | Define and relate a scientific concept, or assertion with assumptions and provenance, that will recur across multiple talks or projects |
| Method note          | Explain a reusable method that deserves an independent explanation                                                                      |
| Literature note      | Summarize a study or result that might change the approach or interpretation of a user's project                                        |
| Contact note         | Track a relevant researcher or laboratory, record expertise, shared objects, and follow-up history                                      |
| Project opportunity  | Evaluate a possible research direction, or describe an extended action that requires more than a single task checkbox                   |
| Field map note       | Compare divergences that reveals a field-level fault line: different positions, methods, laboratories, etc                              |

> [!TIP] Extraction rule
> An event note may link to many atomic notes. Each atomic note should define only one durable object.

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

Evaluation:

| Criterion       | Rating | Note |
| --------------- | ------ | ---- |
| Relevance       |        |      |
| Novelty         |        |      |
| Evidence        |        |      |
| Assumptions     |        |      |
| Transferability |        |      |
| Urgency         |        |      |
| Contact value   |        |      |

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

-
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

1. Sweep every event note without fully processing all of them.
2. Add missing metadata: event type, speaker, affiliation, session, tags.
3. Mark each event with a relevance rating.
4. Extract action items into the conference action note.
5. Add high-value people to the people graph.
6. Add opportunities to the research opportunities note.
7. Promote at most three items into durable knowledge notes.
8. Select tomorrow's priority events.
9. Write one daily synthesis paragraph.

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

- Review every event note.
- Delete or archive notes with no reusable value.
- Convert high-value capture into atomic notes.
- Consolidate duplicate references.
- Send follow-up emails within one week.
- Add project-specific implications to project notes.
- Add selected studies to the reading queue.
- Write a final synthesis note.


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
    2026-07-01_keynote_speaker-title.md
    2026-07-01_talk_speaker-title.md
    2026-07-01_poster_presenter-title.md
    daily/
      2026-07-01.md
      2026-07-02.md
    questions/
      q-research-question.md
    people/
      person-name.md
    references/
      reading-queue.md
    leads/
      lead-title.md
```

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

-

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
| [Session capture](../../../utils/templates/capture/session.md)     | keynotes, tutorials, contributed talks, and panels |
| [Poster conversation](../../../utils/templates/capture/poster.md)  | poster interactions                                |
| [Networking lead](../../../utils/templates/capture/networking.md)  | follow-up objects created by conversations         |
| [Daily sweep](../../../utils/templates/capture/daily-sweep.md)     | daily processing during the conference             |
