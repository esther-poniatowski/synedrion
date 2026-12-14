---
role: audit
status: draft
aliases:
  - Audit of the conference procedure after Cognitive Computational Neuroscience 2026
tags: []
date: "2026-10-14"
purpose: "assesses three routes for closing the CCN 2026 records and governing future conference capture"
targets:
  - "[Conference session skeleton](https://github.com/esther-poniatowski/geonexus/blob/6c15eea47695b3ee0ff55162e05a503485c81e4f/templates/capture/session.md)"
  - "[Cognitive Computational Neuroscience 2026](https://github.com/esther-poniatowski/geonexus/blob/6c15eea47695b3ee0ff55162e05a503485c81e4f/conferences/2026-08_ccn/_index.md)"
  - "[Computational Consciousness Science](https://github.com/esther-poniatowski/geonexus/blob/6c15eea47695b3ee0ff55162e05a503485c81e4f/conferences/2026-08_ccs/_index.md)"
  - "[Modeling and Understanding Human Brain Computation at Scale](https://github.com/esther-poniatowski/geonexus/blob/6c15eea47695b3ee0ff55162e05a503485c81e4f/conferences/2026-08_brain-computation/_index.md)"
---

# Audit of the conference procedure after Cognitive Computational Neuroscience 2026

This audit compares three strategies to revise the conference procedure. The proposed route first separates live capture from post-event closure. The route then tests each change on the August records.

## Proposed work

Each row changes the procedure and applies the same change to the records. The pilot must succeed before the remaining work begins.

| Planned change | Procedure | August records | State | Completion test |
| --- | --- | --- | --- | --- |
| Test the closure rule | Remove fixed success counts and the demand to interpret every record on the same day. Use three determinants: consumer, recoverability and urgency. | Test one high-relevance record, one record cited downstream, one low-relevance record and one empty record. | proposed | Each record reaches one outcome without another criterion. |
| Reduce the event skeleton | Replace `One-line triage` and `Before leaving` with one `Outcome` block. Preserve raw capture. | Record the outcome, consumer, durable output and pending act for each scientific event. Complete other metadata only when it affects the outcome. | proposed | No processed record retains an unresolved placeholder. |
| Classify absent capture | Distinguish unattended events, missed notes and recoverable recordings. Require a named consumer before consulting published sources or recordings. | Mark the three known unattended events with `attended: false`. Classify the four other empty or programme-only records from their contents. | proposed | Each shell is archived or assigned one bounded recovery task. |
| Reconcile existing outputs | Require each durable output to cite its conference source. Require each source to point to the output without duplicating it. | Start with the eight records rated 3 and the records cited by 23 downstream files. Register existing outputs before deriving new ones. | proposed | Each claim and contact outcome has one canonical owner. |
| Close the remaining scientific records | Use the existing score only to sequence records. Use the closure rule to choose the outcome. | Process records rated 2 after the first batch, followed by records rated 1 and 0. Process unrated records last. | proposed | Every scientific record becomes `stable` or `archived`. |
| Process poster photographs | Add a route that identifies the board, names the consumer, extracts unique facts and verifies the durable output. | Map the 23 Poster A photographs to retained rows. Build the missing map for the 19 Poster E photographs. | proposed | Each photograph maps to an output or an explicit discard proposal. |
| Separate navigation from scientific content | Require event indexes to orient the reader and register every record. Create a synthesis only when comparison across events produces a new result. | Complete both satellite indexes. Move their opening remarks into dated event records. | proposed | Every record is statically reachable, and no index contains raw capture. |
| Consolidate work state | Keep each pending act in the narrowest `TODO.md`. Use `status` to record the remaining work on a file. | Preserve the current task edits. Cancel the tasks to remove dates and add a processed field. | proposed | One task list owns each pending act. |
| Validate the procedure | Test retrospective recovery before testing the live procedure at another event. | Run the repository checks after each coherent batch. | proposed | The procedure becomes `draft` after recovery and can become `stable` only after a live test. |

## Corpus evidence

The August corpus distinguishes successful capture from unfinished closure.

| Area | Observation | Bearing on the procedure |
| --- | --- | --- |
| Scientific records | All 37 records remain `inbox`, although 30 contain substantive capture. No record names its presenter or a governing question. | Status and required metadata do not reveal which records have already served the research programme. |
| Relevance values | Eight records are rated 3, six are rated 2, twelve are rated 1 and four are rated 0. Seven remain unrated. | The `relevance` field can order the work, but it cannot determine the outcome. |
| Existing use | Twenty-three files in `contacts/`, `exchanges/` and `projects/` cite August records. | Some records already support durable outputs despite their `inbox` status. |
| Empty records | Four records are empty. Three further records contain only programme details. | Unattended events, missed capture and unprocessed records require distinct outcomes. |
| Satellite indexes | One satellite index lists only one talk. The other lists no talk. Both depend on dynamic queries and contain opening remarks. | The same files guide the reader, preserve raw capture and synthesize scientific content. |
| Poster records | Poster A screens 43 posters and has 23 photographs. Poster E has 19 photographs without an equivalent screening record. | The photographs cannot yet be retained or discarded by a recorded criterion. |

The corpus reveals one underlying defect: the procedure specifies capture in detail but gives each record no economical route to closure. The same-day stages require the researcher to interpret each record during the event. Those stages also require immediate links and tasks.

## Candidate procedures

The audit assesses three candidate procedures against the observed failure.

| Option | Gain | Cost | Assessment |
| --- | --- | --- | --- |
| Enforce the current procedure | Preserves the existing stages and templates. | Retains the same-day workload that was not completed. The current procedure also requires fields to be completed retrospectively when they may not alter the outcome. | rejected |
| Add more capture fields | Makes missing metadata more visible. | Increases live effort without specifying how a record terminates. | rejected |
| Separate capture from closure | Keeps live work short and lets the researcher interpret records after the event. The same rule can close existing records. | Requires a template change and a retrospective pass through the corpus. | proposed |

## Closure rule

The closure rule has three inputs.

| Determinant | Question | Effect |
| --- | --- | --- |
| Consumer | Which project, research question, contact or synthesis will use the captured facts? | A named consumer permits extraction or recovery. No consumer selects `Archive`. |
| Recoverability | Does the capture preserve facts absent from published sources and recordings? | Preserve unique facts in the source. Do not rewrite facts already published or recorded. |
| Urgency | Would delay lose access to a person, resource or opportunity? | Only urgent interpersonal acts must occur on the same day. |

The determinants admit four outcomes:

- **Extract:** a named consumer needs a result contained in the capture.
- **Retain as source:** the capture provides unique facts for an existing durable output.
- **Recover externally:** a named consumer needs missing facts available from a published source or recording.
- **Archive:** no current consumer needs the capture, or another source preserves the relevant facts.

## Output constraints

The proposed work remains subject to seven constraints:

- Dated event records retain the prefix required by the [date-prefix rule](https://github.com/esther-poniatowski/geonexus/blob/6c15eea47695b3ee0ff55162e05a503485c81e4f/docs/rules/naming-patterns.md).
- The existing [status lifecycle](https://github.com/esther-poniatowski/geonexus/blob/6c15eea47695b3ee0ff55162e05a503485c81e4f/docs/rules/status-lifecycle.md) records processing state, so no additional processed field is introduced.
- Each event index registers every record and contains no raw scientific capture.
- Each durable result has one canonical owner. A source record links to that owner without restating the result.
- A claim promoted from live capture is checked against a published source or recording before it enters a durable scientific note.
- The researcher should consult recorded media only for a named consumer.
- The researcher must approve each photograph before it is removed.

The procedure should move from `superseded` to `wip` while the retrospective pass tests the procedure. After the pass closes every August record, the procedure can become `draft`. The procedure can become `stable` only after a live test at another event.
