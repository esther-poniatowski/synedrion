---
role: procedure
status: wip
aliases: ["Live capture"]
tags: []
purpose: "limits the work owed during an event to free capture and to urgent acts"
---

# Live capture

During an event, each record receives free capture, and the record is interpreted only at the [record closure](record-closure.md). On the day of capture, only urgent acts are owed.

## YAML talk records

Open the prepared record or start one with a talk identifier, an edition, a kind, and status `initialized`. Leave the presenters field absent when the speakers are unknown. Write observations and questions in live capture. In Ekphrasis, the retained items and uses open folded. Select live capture in the outline to reach it directly. Set `captured` once the record contains live notes awaiting [review](record-closure.md).

## Markdown capture notes

1. At the start of a session, open its record: the record prepared at [programme screening](programme-screening.md), or a new record made from the packaged session skeleton (`synedrion:data/skeletons/session.md`).
2. Capture freely in the `Live capture` section, with priority to the material absent from every published source.
3. List in `Works presented` the works of the presenter on which the talk rests, each with the address of its preprint or of its publication.
4. At the end of the session, note an [output kind](https://github.com/esther-poniatowski/geonexus/blob/6c15eea47695b3ee0ff55162e05a503485c81e4f/specs/vocabulary/keys.yml) when the kind is already evident. The `Projects` section and the `Outcome` block are filled at closure.
5. Record each urgent act on the same day, as a task in the task list of the event.
6. Leave the record in the status `inbox`. A session prepared and not followed receives `attended: false`.

At a poster, the record is made from the packaged poster skeleton (`synedrion:data/skeletons/poster.md`). The question prepared at screening is asked first. The photographs taken at the board are processed under the [procedure for visited posters](poster-post-visit-processing.md).

> [!TIP] Urgency rule
> An act is urgent when a delay would lose access to a person, a resource or an opportunity.

## Material owed priority

Published sources (slides, preprints, proceedings and recordings) remain available after the event. Therefore, capture must give priority to the material absent from these sources:

- the reason why a speaker chose a method;
- the conditions under which a method fails in practice;
- the assumptions held implausible in the field;
- the problems still unsolved in a laboratory;
- the people controlling a dataset, an implementation or an experimental system.

> [!WARNING] Excluded during the event
> - Verbatim transcription.
> - Capture of content already carried by a published source.
> - Refinement of the notes.
