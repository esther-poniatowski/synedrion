---
role: procedure
status: wip
aliases: ["Programme screening"]
tags: []
purpose: "selects the sessions and the posters of an event that bear on the active projects, before the event opens"
---

# Programme screening

The programme of an event is screened before the event opens, against the [active projects](https://github.com/esther-poniatowski/geonexus/blob/6c15eea47695b3ee0ff55162e05a503485c81e4f/projects/_index.md) and their open questions. The screening decides which sessions to attend and which posters to visit. The screening also names the projects that will consume each future record.

## Sequence

1. List the open questions of each active project, as stated in the notes of that project.
2. Read the title and the abstract of each item of the programme, and retain each item that serves an active project, whether or not it bears on an open question.
3. Give each retained item a [bearing level](https://github.com/esther-poniatowski/geonexus/blob/6c15eea47695b3ee0ff55162e05a503485c81e4f/specs/vocabulary/keys.yml), and one sentence naming the project concerned, with its question for a `direct` item.
4. For a YAML talk, create an `initialized` entry and give it the edition identifier, a talk identifier and kind, and any known program details. Keep the screening decision from step 3 with the event. For a Markdown session, use the packaged session skeleton (`synedrion:data/skeletons/session.md`) and fill its `Projects` section from step 3.
5. File the retained posters of each poster session in one screening note, held in the folder of that session, as in the [screening of poster session A](https://github.com/esther-poniatowski/geonexus/blob/6c15eea47695b3ee0ff55162e05a503485c81e4f/conferences/2026-08_ccn/posters-a/poster_session-a-screening.md). Prepare one question for each retained poster.
6. Rank the retained items by bearing level. When two retained items overlap, attend the item of higher level.
7. List the presenters of the `direct` items as the researchers to approach, each with one offer and one request prepared.

> [!TIP] Retention rule
> An item is retained when its bearing on an active project fits in one sentence naming the project.

> [!INFO] Provenance
> A screening rests on titles and abstracts alone, so each level assigned by a screening is provisional. The level is confirmed or revised when the record closes, under the [record closure](record-closure.md).

## Researchers to approach

The offer and the request prepared at step 7 each name one resource:

| Item | Content |
| --- | --- |
| Offer | a resource useful to the presenter, such as a method, an implementation or a benchmark |
| Request | a resource available from the presenter, such as a reference, a dataset or an introduction |
