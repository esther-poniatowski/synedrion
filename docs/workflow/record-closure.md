---
role: procedure
status: wip
aliases: ["Record closure"]
tags: []
purpose: "helps a researcher select material worth retaining after a scientific event"
---

# Record closure

## YAML talk records

Review the live capture for items worth finding again. Give each retained item an identifier and a kind, then state its content. A claim records an assertion or interpretation. A result records a finding reported from a proof, analysis, simulation, or measurement. A citation keeps a passage with its attribution, while a reference identifies a resource to consult. Identify the speaker and the slide, paper, or exchange when they help recover the item. Say explicitly when a statement is an inference from the capture.

When several items serve the same purpose, give that use one entry. Select an action and list the identifiers of the items it draws on. In the details, specify what to do with the material and why.

- **apply** when you can put the material to work in an activity
- **investigate** when a claim needs checking, a candidate needs evaluation, or a question warrants further work
- **support** when the material supplies evidence or an example for a point. Name the point in the details.
- **follow up** when the material provides a reason to start or continue an exchange

An item can contribute to several uses. Leave it without a use entry when its purpose is still open. Leave unselected material in the live capture.

When a use is complete, record what it yielded in its outcome. Link the resulting work when available. A method trial that rules out the method has an outcome. Pending uses can remain alongside completed uses.

Before closing the record, check that retained item identifiers are unique and that every use points to items in the same talk. JSON Schema checks record shape and status. Ekphrasis checks the uniqueness rule and Anagraphe checks the local references. Check the identifiers by hand when reviewing outside those tools.

Confirm or revise the bearing of the talk, which is the strongest level among the projects that it serves. Enter `attended: false` for a talk planned but not followed.

Set the status to the stage the researcher has reached.

| Status | When to set it |
| --- | --- |
| `initialized` | The researcher has prepared the entry from the programme or entered it on site. |
| `captured` | The record holds live notes that await review. |
| `processed` | The researcher has reviewed the record and entered any items worth retaining. The review may yield zero items. |
| `used` | At least one use has a recorded outcome. |

Keep `processed` when the record lists only intended uses.

## Markdown capture notes

Under the existing Markdown workflow, each capture record ends as `Integrated` or as `Dropped`. A record is `Integrated` once its selected material has reached its owners. A record is `Dropped` when no project consumes its material.

### Sequence

1. Order the records by [bearing level](https://github.com/esther-poniatowski/geonexus/blob/6c15eea47695b3ee0ff55162e05a503485c81e4f/specs/vocabulary/keys.yml): `direct` first, then `indirect`, then the records without a level. Within one level, close first the records already cited by other notes.
2. Link each record to the notes that already cite it, before deriving any new output.
3. Fill the `Projects` section, naming each consuming project with its reason, and confirm or revise `bearing`.
4. Complete `Works presented`, and replace the preprint of each work by its publication when the work is published.
5. Select the material of the record by output kind, and incorporate each item into its destination, with the work owed at the bearing level of the record.
6. For a `direct` record, check each claim against its publication or its recording before the claim enters a durable note.
7. Fill the `Outcome` block, and set `outputs`. An `Integrated` record moves to `stable`, and a `Dropped` record moves to `retired`.
8. Delete the raw capture once each selected item has reached its owner.

### Closure rule

| Determinant | Question | Effect |
| --- | --- | --- |
| Consumer | Which project, question or contact will use the captured material? | When a consumer is named, material may be extracted for that consumer. When no consumer is named, the record is `Dropped`. |
| Recoverability | Does the capture hold facts absent from the publications and the recordings? | Unique facts are incorporated into their owner. Published facts are cited, never rewritten. |
| Urgency | Does an act meet the [urgency rule](live-capture.md)? | The act becomes a task on the day of capture. |

When a consumer needs facts missing from the capture, one bounded task recovers them from a publication or a recording. The record stays open until that task completes. A recording is consulted only for a named consumer, whether the session was attended or not.

| Absent capture | Mark | Outcome |
| --- | --- | --- |
| Session not attended | `attended: false` | `Dropped`, unless a consumer justifies a recovery task |
| Session attended without notes | no mark | one recovery task when a consumer and a recording exist, `Dropped` otherwise |

### Output kinds

Each kind of selected material has its own destination and completion test. Each completion test states the work owed at the `direct` level.

| Kind | Selected material | Destination | Completion test |
| --- | --- | --- | --- |
| `claim` | A proposition or an empirical result bears on a research question. | The project note or research note stating the question. | The claim is checked against a publication or a recording, and incorporated into the note. |
| `method` | A method, a model, a dataset or an implementation can serve current work. | The project note that can use the method. | The reusable element is incorporated. A method still to evaluate receives one bounded task. |
| `question` | A limitation or an open question changes a research agenda. | The project note owning the agenda. | The question or the limitation is incorporated at the point of the agenda that it changes. |
| `reference` | A publication or a resource warrants later reading. | The literature task list, or an existing literature record. | One reading task or one existing record names the resource and its intended use. |
| `contact` | A person or an interaction warrants follow-up. | The [contact profile](https://github.com/esther-poniatowski/geonexus/blob/6c15eea47695b3ee0ff55162e05a503485c81e4f/docs/rules/contact-profiles.md), or the task list of the event. | The profile or the task states the reason for contact, and the next action, if any. |

### Bearing levels

| Level | Work owed |
| --- | --- |
| `direct` | The completion test of each output kind applies in full. |
| `indirect` | Each item receives one pointer from its destination, or one task, with no check against a publication. The check becomes due only when the item turns `direct`. |
| `none` | The record is `Dropped`, and carries no output kind. |

### Constraints on the outputs

- A durable output cites its record, and the record links to the output without restating the content of the output.
- A record keeps only its own material, with links to the owners of the remaining material.
- No file is created solely to preserve raw capture. Version history serves only for emergency recovery.
- The `Works presented` section stays open after closure, until each work presented is published.
- Each pending act is recorded in the narrowest task list.
