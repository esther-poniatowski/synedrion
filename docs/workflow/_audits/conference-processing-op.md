---
role: audit
status: draft
aliases:
  - Audit of the conference procedure - OP version
tags: []
date: "2026-10-14"
purpose: "diagnoses why the August conference records stayed unprocessed, and plans how to revise the procedure while applying the revised procedure to those records"
targets:
  - "[Conference session skeleton](https://github.com/esther-poniatowski/geonexus/blob/6c15eea47695b3ee0ff55162e05a503485c81e4f/templates/capture/session.md)"
  - "[Cognitive Computational Neuroscience 2026](https://github.com/esther-poniatowski/geonexus/blob/6c15eea47695b3ee0ff55162e05a503485c81e4f/conferences/2026-08_ccn/_index.md)"
  - "[Computational Consciousness Science](https://github.com/esther-poniatowski/geonexus/blob/6c15eea47695b3ee0ff55162e05a503485c81e4f/conferences/2026-08_ccs/_index.md)"
  - "[Modeling and Understanding Human Brain Computation at Scale](https://github.com/esther-poniatowski/geonexus/blob/6c15eea47695b3ee0ff55162e05a503485c81e4f/conferences/2026-08_brain-computation/_index.md)"
---
# Audit of the conference procedure - OP version

## Diagnosis

Targets: 

- the three August events (the CCS satellite, the Human Brain Computation satellite and CCN), that hold 37 session records, 6 poster folders and 2 networking records;
- the capture templates;
- notes outside `conferences/` link back to these records.

**1. Notes were taken during the talks, but none was triaged.** In all 37 session records, the line `Tier: central | adjacent | skip` and the field `One decision:` are still empty, and every record has status `inbox`. The content sits in free prose under the empty template, between 75 and 2,000 words per talk.

**2. The preparation stage never took place.** The `questions` field is empty in all 37 records. None of the conference-level outputs exists: question notes, daily sweeps, opportunity note, action register, field-map synthesis, reading queue.

**3. Relevance has two competing scales, and neither names a reason.** Thirty records were graded 0–3 after the event, but no grade names the project concerned or why it applies. The note body carries a second scale (central / adjacent / skip) for the same judgment.

**4. Four practices produced usable material, and the method describes none of them:**

| Practice | Where | Form |
| --- | --- | --- |
| Screening the programme against the open questions of named projects | [Session A screening](https://github.com/esther-poniatowski/geonexus/blob/6c15eea47695b3ee0ff55162e05a503485c81e4f/conferences/2026-08_ccn/posters-a/_index.md) | Stated 0–3 grading rule, one "Bearing" sentence per poster, 43 of 99 posters kept |
| One table per block of talks | [Theory and methods talks](https://github.com/esther-poniatowski/geonexus/blob/6c15eea47695b3ee0ff55162e05a503485c81e4f/conferences/2026-08_ccn/talks_theory-methods.md) | Title, authors, content and bearing |
| Triage of people met against a stated criterion | [Mind Matching triage](https://github.com/esther-poniatowski/geonexus/blob/6c15eea47695b3ee0ff55162e05a503485c81e4f/conferences/2026-08_ccn/networking_mind-matching.md) | Relevance plus a Decision column, then profiles in `contacts/` |
| Follow-up actions recorded as tasks | `TODO.md` files | Inline tasks with dates, following the task-tracking rule, instead of the method's lead notes |

**5. Unprocessed material remains.**
- 41 poster photographs (22 in session A, 19 in session E) are git-ignored and have not been read.
- Poster sessions B, C, D and F are empty.
- 7 sessions were unattended or never processed. None carries the `attended: false` key that the vocabulary provides for this case.

**6. Some files conflict with existing rules.**
- The CCN task "Remove date from the file names" contradicts the [naming rule](https://github.com/esther-poniatowski/geonexus/blob/6c15eea47695b3ee0ff55162e05a503485c81e4f/docs/rules/naming-patterns.md). That rule keeps the date prefix for event records and uses the Tsao file as its example.
- Both satellite indexes contain the notes taken during the opening remarks, although indexes should stay lightweight. The Human Brain Computation index also has an empty QUESTION callout.
- The method repeats content that other files already own:
  - networking is covered by the [networking procedures](https://github.com/esther-poniatowski/geonexus/blob/6c15eea47695b3ee0ff55162e05a503485c81e4f/docs/practice/networking/_index.md);
  - the contact template is set by the contact-profiles rule;
  - leads are handled by the task-tracking rule;
  - folder layout is set by the organization rule.
- The `people/`, `leads/` and `daily/` folders that the method proposes contradict the current vault structure.

**7. Timing: the Royaumont workshop runs 14–16 October 2026, so it starts today.** It is the first event the revised method will apply to.

**Root cause.** The method asks for a lot within the event day itself:
- 8 stages;
- 5 kinds of output notes;
- 7 end-of-conference deliverables;
- a 7-criterion evaluation per event.

All interpretation is scheduled on the day of the event. During six days of conference and satellites this cost more time than was available, so only note-taking actually happened. The practices that worked had two things in common:
- they judged relevance against open questions that the projects already hold;
- they ran after the event, one session or block of talks at a time, rather than one claim at a time.

## Design of the revised method

1. **Judge relevance against existing project questions.** The open questions already stated in the projects replace conference-specific question notes, so each question has one source.
2. **During the event, require only two things:** free note-taking, and one closing line per session giving the grade, the project concerned and one decision. Processing on the same day becomes optional.
3. **Process after the event, sorted by grade.** Sessions graded 2 or more are processed fully. Sessions graded 0–1 are closed with a one-line decision.
4. **File outputs in the places that already exist:**
   - tasks in `TODO.md`;
   - people in `contacts/`;
   - references in `literature/`;
   - implications in the project notes.
   The conference index is the only summary at conference level.
5. **Split the method into one note per phase,** each based on a practice that worked:

| Proposed note | Phase | Based on |
| --- | --- | --- |
| `programme-screening.md` | Before | The posters-a screening |
| `live-capture.md` | During | The free notes actually taken, plus the closing line |
| `session-processing.md` | After | The Theory & Methods table and the three summary points in the Tsao record |
| `poster-processing.md` | After | The posters-a table, filled from photographs, which are deleted afterwards |
| `conference-closure.md` | After | The event index, the task list, and links back into projects |

Networking stays in its own module, and the note-taking method only links to it.

## Plan

Each step revises one note of the method and applies it to the CCN records in the same pass. Every batch starts with a pilot on one or two records, so a flaw in the note is fixed before it reaches every file.

- **Step 0 — Royaumont field card (today, optional).** Draft `live-capture.md` first, in a minimal form, for use at the workshop. Visitors to your posters are handled by the existing [follow-up procedure](https://github.com/esther-poniatowski/geonexus/blob/6c15eea47695b3ee0ff55162e05a503485c81e4f/docs/practice/networking/poster-visitor-follow-up.md).
- **Step 1 — Split and prune the method.**
  - Move the content that survives from `academic-conference-note-taking.md` into the new notes, and delete the parts that other files own.
  - Update the note-taking index, lift the `superseded` status, and resolve the ==FIX== marker in the [conferences index](https://github.com/esther-poniatowski/geonexus/blob/6c15eea47695b3ee0ff55162e05a503485c81e4f/conferences/_index.md).
- **Step 2 — Template and metadata.**
  - Merge "One-line triage" and "Before leaving" into one closing block, as your CCN task list already suggests.
  - Add a key naming the projects a session bears on, if you approve it.
  - Mark the 7 unattended sessions `attended: false`.
  - Apply this to the 37 records: the empty template block is replaced and the notes are kept.
- **Step 3 — Grade every record against the projects.** Grade the 7 ungraded records, and give all 37 a project and a bearing sentence.
- **Step 4 — Process the sessions.**
  - Pilot on Michel (CCS) and on the Representations or Transformations debate (CCN), then wait for your review.
  - Process the other 12 records graded 2–3.
  - Close the 16 records graded 0–1 with one decision each.
  - Change each status from `inbox` to the outcome.
- **Step 5 — Posters.**
  - Read the 41 photographs and identify each poster number and title.
  - Add rows to the tables for sessions A and E.
  - Settle sessions B, C, D and F.
  - Delete the photographs only after you approve.
- **Step 6 — Close each event.**
  - Move the opening-remarks notes out of the indexes into session records, and fill or remove the empty QUESTION callout.
  - Consolidate the task lists and add links back from the project notes.
  - Settle the YouTube backlog.
- **Step 7 — Validation.** After each step, run the [commit checkers](https://github.com/esther-poniatowski/geonexus/blob/6c15eea47695b3ee0ff55162e05a503485c81e4f/docs/rules/validation.md) and make one commit on `main`.

When writing the method notes, load the prose skills that this repository requires (`audit-protocol`, `prose-writing-style`, `reasoning-and-exposition`, `markdown-syntax`).

## Decisions needed

1. **Notes after processing:** should they stay below the processed record (as now), move to an archive, or be deleted? 
   *Answer*: Original notes can be deleted after new notes are created.
2. **Processing threshold:** should 2 or more mean full processing (14 sessions), with 0–1 closed in one line? 
   *Answer*: Distinguish the required processing depth for 2 and 3. Moreover, instead of a grade, indicate relevance or intended use via a finite set of keywords.
3. **Date prefixes:** should the file names lose their dates, as the CCN task says, or keep them, as the naming rule requires?
   *Answer*: Drop the date, which is not relevant. The important aspects of a note is their topic and presenter. The date can be recovered from a metadata field.
4. **The 7 unattended sessions:** should they be processed from the YouTube recordings, or closed as `attended: false`? 
   *Answer*: Settle this question per session, depending on the estimated relevance. Attended sessions can also benefit from processing their respective recordings.
5. **Project field:** should the project a session bears on be a new metadata key (this changes the [key vocabulary](https://github.com/esther-poniatowski/geonexus/blob/6c15eea47695b3ee0ff55162e05a503485c81e4f/specs/vocabulary/keys.yml)) or a section in the note body?
   *Answer*: A section that lists the projects, each with a brief specification of why this session might be relevant.
