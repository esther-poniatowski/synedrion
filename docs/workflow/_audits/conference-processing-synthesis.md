---
role: audit
status: draft
aliases:
  - Synthesis of the conference procedure audits
tags: []
date: "2026-10-14"
purpose: "settles one route for revising the conference procedure and closing the August records, from two audits and the answers of the researcher"
targets:
  - "[Closure audit](docs/workflow/_audits/conference-processing-after-ccn-2026.md)"
  - "[OP audit](docs/workflow/_audits/conference-processing-op.md)"
---

# Synthesis of the conference procedure audits

One route is settled here for two tasks: revising the conference procedure, and closing the August records with the revised procedure. The route draws on three sources:

- the [closure audit](conference-processing-after-ccn-2026.md);
- the [OP audit](conference-processing-op.md);
- the answers of the researcher, recorded at the end of the OP audit.

> [!TIP] Precedence between the sources
> The answers of the researcher prevail over both audits. A count measured in the vault prevails over a count stated by either audit.

## Merged plan

When a step revises the procedure, it applies the revised procedure to the records in the same pass. A step is complete when its test holds. After each step, the repository checkers run and one commit records the batch.

- **Ratify the open choices.** The researcher ratifies the [output kinds](#output-kinds), the [bearing levels](#bearing-levels) and the [amended naming rule](#date-prefix). *Test*: the three choices are recorded in the vocabulary and in the naming rule.
- **Reduce the session skeleton, before the Royaumont sessions.** In the [session skeleton](https://github.com/esther-poniatowski/geonexus/blob/6c15eea47695b3ee0ff55162e05a503485c81e4f/templates/capture/session.md), an `Outcome` block and a `Projects` section replace `One-line triage` and `Before leaving`. The block records either `Integrated`, with links to the canonical owners, or `Dropped`, with one reason. *Test*: a note made from the skeleton validates untouched.
- **Split the procedure.** One note per phase replaces the deprecated procedure. The fixed success counts are dropped, and so is the content owned by other modules. The procedure moves to `wip`, and the `==FIX==` marker of the conferences index is resolved. *Test*: every surviving rule has one owner.
- **Change the vocabulary and the file names.** The `outputs` and `bearing` keys replace `relevance` in the vocabulary and in the capture skeletons. The three unattended sessions receive `attended: false`, and every session receives its required `presenter` value from the programme. Multi-speaker sessions use a list. Once the naming rule is amended, a collision scan identifies the session records that can lose their date prefix. Eligible session records are renamed with `git mv`, and their inbound links are updated in the same commit. *Test*: no renamed path retains an inbound reference, no new broken link appears, and every session passes the frontmatter checker.
- **Pilot the closure rule** on the four contrasting records specified by the closure audit. *Test*: each record reaches `Integrated` or `Dropped`, or receives one bounded recovery task before that decision.
- **Reconcile the existing outputs.** The eight records rated 3 come first, followed by the records cited by the 23 downstream files. Existing outputs are registered before new outputs are derived. *Test*: each claim and each contact outcome has one canonical owner.
- **Close the remaining records**, in decreasing order of their former rating, with unrated records last. Selected material is incorporated into its canonical owner; all other raw capture is deleted, as the [resolution on raw capture](#raw-capture) requires. *Test*: every record is `stable` or `archived`, and the procedure moves to `draft`.
- **Classify the absent capture.** The seven records without capture are split into unattended events, missed notes and recoverable recordings, and each recording is consulted only for a named consumer. *Test*: each record is archived or assigned one bounded recovery task.
- **Process the posters.** A screening record is built for session E, and the 42 photographs of sessions A and E are mapped to rows. Then, sessions B, C, D and F are settled. *Test*: each photograph maps to an output or to a proposed discard, and the researcher approves each photograph before it is deleted.
- **Repair the event indexes.** Each index registers every record of its event. The opening remarks leave the two satellite indexes for records of their own, and the empty `QUESTION` callout is filled or removed. *Test*: every record is reachable by a static link, and no index holds raw capture.
- **Consolidate the task lists.** The CCN task asking for a processed field is cancelled, and the task asking to remove dates is closed by the renaming step. *Test*: one task list owns each pending act.
- **Close the Royaumont records** with the closure rule. *Test*: each record reaches `Integrated` or `Dropped`, and the procedure moves to `stable`.

## Converging recommendations

The records support two coupled causes. First, the procedure required the researcher to interpret and follow up on each record on the day of capture. Second, the procedure supplied no low-cost rule for closing a record after the event. Therefore, capture was the only stage completed consistently in August, although some records already produced downstream notes and contact work. Seven recommendations address these causes in both audits, and they are adopted unchanged:

- **Capture and closure are separated.** Live work stays short, and each record is interpreted after the event.
- **One closing block replaces two.** The block merges `One-line triage` and `Before leaving`. Raw capture stays below the block only while the record awaits closure.
- **A pilot precedes each batch.** Each change of the procedure is applied to a few records, and corrected, before reaching the remaining records.
- **Outputs go to their existing owners.** Each output goes to the module that already owns its kind, such as the narrowest `TODO.md` for a pending act or `contacts/` for a researcher.
- **The status records whether a record is closed.** A record leaves `inbox` when it closes, so no processed field is added.
- **Event indexes orient and register.** An index holds links to records, and holds no raw capture.
- **A photograph is deleted only after it maps to a row.** The researcher also approves each photograph before it is deleted.

## Unique refinements

Each audit also proposes refinements absent from the other, and the answers of the researcher add two more. The refinements are compatible with the converging recommendations. Each refinement is adopted as stated, except where a resolution in the section on divergences modifies its terms.

| Refinement | Source | Effect on the plan |
| --- | --- | --- |
| Closure rule | Closure audit | Each record ends as `Integrated` or `Dropped`. Recoverability and urgency decide whether a bounded recovery task precedes that decision. |
| Existing outputs first | Closure audit | Files outside `conferences/` already cite August records, so their outputs are registered before new outputs are derived. |
| Links in both directions | Closure audit | A durable output cites its record, and the record points to the output without restating the selected content. |
| Claims checked before reuse | Closure audit | A claim from live capture is checked against the published study or the recording before it enters a durable note. |
| Absent capture classified | Closure audit | An unattended event, missed notes and a recoverable recording each receive a distinct outcome. |
| Completion test per change | Closure audit | Each step of the merged plan ends on a stated test. |
| No fixed success counts | Closure audit | The procedure sets no target number of promoted claims or replies. |
| Conditional synthesis | Closure audit | A synthesis across events is written only when the comparison yields a result absent from each record. |
| Staged status of the procedure | Closure audit | The procedure moves from `wip` to `draft` once the August records close, and to `stable` after a live test. |
| Programme screened in advance | OP audit | Before an event, each programme item receives a bearing level, as in the [session A screening](https://github.com/esther-poniatowski/geonexus/blob/6c15eea47695b3ee0ff55162e05a503485c81e4f/conferences/2026-08_ccn/posters-a/_index.md). The screening names the consumers before any capture. |
| One note per phase | OP audit | Four notes, one per phase of an event, replace the deprecated procedure. The OP audit proposed a fifth note for poster photographs, but the [procedure for visited posters](https://github.com/esther-poniatowski/geonexus/blob/6c15eea47695b3ee0ff55162e05a503485c81e4f/docs/practice/networking/poster-post-visit-processing.md) already owns that step. |
| Content owned by another module | OP audit | Content already owned by another module, such as networking or contact profiles, stays in that module, and the procedure links to the module. |
| Practices codified | OP audit | The table per block of talks and the triage table with a decision column become forms of the procedure. |
| Royaumont as the first live event | OP audit | The workshop runs from 14 to 16 October 2026, so the reduced skeleton must exist before its first session. |
| Projects section | Researcher | The body of a record lists each project concerned, with the reason why the session bears on that project. |
| Recordings for attended sessions | Researcher | A recording may also complete an attended session, decided per session. |

## Corrected measurements

Two counts differ between the audits, and a third is stated by one audit alone. Each count was measured again on 14 October 2026.

| Quantity | OP audit | Closure audit | Measured |
| --- | --- | --- | --- |
| Photographs of poster session A | 22 | 23 | 23 |
| Unattended sessions | 7, in its list of decisions | 3 | 3, marked as unattended in the CCN index; the four other records without a rating hold missed or programme-only capture |
| Files in `contacts/`, `exchanges/` and `projects/` citing August records | not counted | 23 | 23 |

## Divergences and resolutions

Seven divergences remain, either between the two audits or between an audit and the answers of the researcher. Each resolution either states a condition under which both positions hold, or adopts one position and names the reason.

### Fate of raw capture

- **Positions.** The closure audit preserves raw capture, and admits a `Retain as source` outcome for capture holding unique facts. The researcher deletes the original notes once the new notes exist.

(raw-capture)=
- **Resolution.** `Retain as source` is removed. Each selected item is incorporated into an existing canonical owner or into the cleaned session record; every unselected item is dropped. The session record retains only the material that it owns, together with links to the canonical owners. The record does not preserve a second copy of that material. Raw capture is deleted after these destinations have been checked. No file is created merely to preserve raw capture. An `Integrated` record becomes `stable`; a `Dropped` record becomes `archived` and retains only its metadata and the reason for the decision. `Recover externally` holds the record open while one bounded task retrieves the missing material. After recovery, the record ends as `Integrated` or `Dropped`. Version history serves only emergency recovery and is not part of the processing method.

### Output kinds and bearing

- **Positions.** In the OP audit, a grade from 0 to 3 sets how deeply a record is processed, with one threshold at 2. In the closure audit, the grade only orders the work, and the closure rule chooses the outcome. The researcher replaces the grade with keywords naming the intended use, and separates the depth owed to a former 3 from the depth owed to a former 2.
- **Resolution.** Two keys replace the grade. The former grade fixed two independent judgments at once, as the [grading rule of poster session A](https://github.com/esther-poniatowski/geonexus/blob/6c15eea47695b3ee0ff55162e05a503485c81e4f/conferences/2026-08_ccn/posters-a/_index.md) shows: the kind of material, and how directly that material bears on an open question. The key `outputs` records the first judgment, and the key `bearing` records the second.

(output-kinds)=
**Output kinds.** Each value names one kind of selected material, with its destination and its completion test. One record may supply several kinds, so the plural key `outputs` holds the union of the kinds over all selected items of the record. Each completion test states the work owed at `direct` bearing:

| Kind | Selected material | Canonical destination | Completion test |
| --- | --- | --- | --- |
| `claim` | A proposition or empirical result bears on a research question. | The project or research note that states the question. | The claim has been checked against a publication or recording and incorporated into the note. |
| `method` | A method, model, dataset or implementation can serve current work. | The project note that can use the method. | The reusable element has been incorporated. If the method must be evaluated, then one bounded task records that work. |
| `question` | A limitation or open question changes a research agenda. | The project note that owns the agenda. | The question or limitation has been incorporated at the point that it changes. |
| `reference` | A publication or resource warrants later reading. | The literature task list or an existing literature record. | One reading action or one existing record identifies the resource and its intended use. |
| `contact` | A person or interaction warrants follow-up. | The existing contact profile or contact task list. | The profile or task states the reason for contact and the next action, when one exists. |

(bearing-levels)=
**Bearing levels.** The bearing of a record is the strongest of its bearings on the projects listed in its `Projects` section. The level fixes the work owed and the place of the record in the queue:

| Level | Criterion | Work owed | Former rating |
| --- | --- | --- | --- |
| `direct` | The material answers, constrains or refutes an open question of an active project. | The completion test of each output kind applies in full. | 3 |
| `indirect` | A project can use the material, although the material bears on no open question. | Each item receives one pointer from its destination or one task, with no check against a publication. A check becomes due only when the item turns `direct`. | 2 |
| `none` | No project consumes the material. | The record is `Dropped`, and carries no output kind. | 0 or 1 |

Records are closed in the order of their bearing, `direct` first. Within one level, the priority of the tasks orders the work. The former ratings only order the August pass, because bearing is assigned when each record closes. The `Projects` section names the consumers and the reason for each connection, and repeats neither the output kinds nor the bearing.

### Date prefix

- **Positions.** Both audits keep the date prefix, since the [naming rule](https://github.com/esther-poniatowski/geonexus/blob/6c15eea47695b3ee0ff55162e05a503485c81e4f/docs/rules/naming-patterns.md) requires it for event records and cites a CCN keynote record as its example. The researcher drops the date, because the topic and the presenter identify a session, and the `day` key holds the date.

(date-prefix)=
- **Resolution.** The answer of the researcher prevails, and the naming rule is amended before any file is renamed. The exception applies only to session records nested inside a dated edition folder. The edition is carried by the folder name, and the date and time by the `day` key. Each session loses its date prefix when its kind, presenter and topic produce a unique name within that folder. When two generated names collide, the date remains or a distinguishing subject term is added. Event folders and event records outside this scope keep the date patterns required by the rule. Therefore, the presenter values and the collision map must be complete before renaming begins.

### Live closing line

- **Positions.** The OP audit requires one closing line per session during the event, giving the grade, the project and one decision. The closure audit requires only urgent interpersonal acts on the same day.
- **Resolution.** The August records support the closure audit: the closing block stayed empty in all 37 records, although it held only two lines. During the event, only urgent acts are obligatory, and an output kind may be noted when the session ends. The `Outcome` block is filled at closure.

### Order of the live test

- **Positions.** The closure audit tests retrospective recovery before any live test. The OP audit drafts a field card for Royaumont before revising the rest of the procedure.
- **Resolution.** Royaumont tests only the capture layer, shared by both audits: the reduced skeleton, with its `Outcome` block left for closure. The closure rule is tested first on the August records. The Royaumont records close after the August pass, so the workshop supplies the live test required for `stable`.

### Closing order

- **Positions.** The OP audit grades all 37 records before processing them by grade. The closure audit reconciles the existing outputs first, starting with the records rated 3 and the records cited downstream.
- **Resolution.** The order of the closure audit is adopted. Existing outputs must be registered first, because an output derived again from the same record duplicates one already filed. Output kinds and bearing are assigned when each record closes, so the separate grading pass of the OP audit is dropped.

### Synthesis across events

- **Positions.** The OP audit makes the event index the only summary of a conference. The closure audit admits a synthesis when comparing events yields a new result.
- **Resolution.** The event index remains the default summary. A synthesis across events is admitted when it yields a result absent from each record, as the closure audit requires. This test excludes a synthesis that only restates its records.
