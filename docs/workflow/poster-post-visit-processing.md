---
role: procedure
status: draft
aliases: ["Processing visited posters", "Visited posters", "Poster processing"]
tags: []
purpose: "drafts the message initiated after visiting a relevant poster"
---

# Processing visited posters

> [!QUESTION]
> During a poster session, an attendee records presentations by photographing selected posters. These raw images must be processed to extract actionable data.

## Sequence

1. Photograph only the figures, their printed values, and the reference list.
2. Hold the images outside the tracked tree, in a directory the repository excludes by name.
3. Transcribe each photographed poster into one trace, before leaving the venue.
4. Delete each image once its trace passes the discard test.
5. Rank the traces by bearing and by contact value.
6. Draft messages down the ranking, then record each outcome. Each retained trace carries a sending date, fixed at triage.

## From photograph to trace

**Problem**: A photograph is disqualified as a record by either of these properties:

- an image cannot be searched, linked, or cited;
- the photographs of one session weigh tens of megabytes, and are therefore too heavy to enter the vault.

[The repository admits source and excludes reference image corpora](https://github.com/esther-poniatowski/geonexus/blob/6c15eea47695b3ee0ff55162e05a503485c81e4f/docs/rules/version-control.md), so the images stay in a directory named in the ignore rules.

**Solution**: Extract an actionable trace from:

- The poster's page on the conference programme, carrying the title, the authors, and the abstract — which remains available after the session. 
- Figures and the reference list from the images.

> [!TIP] Discard test
> An image may be deleted once every element it carries is transcribed into a trace field or reachable from the abstract page. 

> [!WARNING] Exception
>  A figure with no textual counterpart: keep one cropped panel, at the smallest size at which its axes stay legible.

## Trace from poster

### Fields

| Field       | Holds                                                                 |
| ----------- | --------------------------------------------------------------------- |
| Poster      | session, poster number, link to the abstract page                     |
| Presenter   | name, position, laboratory                                            |
| Claim       | result as the presenter states it, in one sentence                    |
| Evidence    | model, recordings, measurement, with its scale                        |
| Limit       | conditions under which the result fails                               |
| Figure      | panel that motivated the photograph                                   |
| References  | works cited on the poster                                             |
| Bearing     | project for which the poster's work matters, and why                  |
| Exchange    | date, subject discussed, question raised                              |
| Disposition | the outcome reached, and the sending date when a message is owed |

### Scientific bearing against Contact value

Two independent determinants decide the disposition of a trace:

- **Bearing** — the poster's work produces a change in a project: in its question, in its method, in its evidence...
- **Contact value** — the presenter can supply material, help or criticism beyond the poster: unpublished results, code, data, objection to the project's argument...

| Bearing            | Contact value                    | Disposition                                                                                |
| ------------------ | -------------------------------- | ------------------------------------------------------------------------------------------ |
| Changes a project  | Supplies more than the poster    | **Message** — one question, drafted first                                                  |
| Changes a project  | Supplies no more than the poster | **Extraction** — the result into the project note, the citation into the reference library |
| Changes no project | Supplies more than the poster    | **Profile** — a contact note, the presenter approached at the next occasion                |
| Changes no project | Supplies no more than the poster | **Rejection** — one line in the trace recording the decision                               |

## Message to a presenter

| Slot           | Holds                                                                                       |
| -------------- | ------------------------------------------------------------------------------------------- |
| Identification | sender, poster, date of the exchange                                                        |
| Recall         | point raised during the conversation, presenter's answer                                    |
| Bearing        | relevance of the poster in the sender's work, and (if possible) specific change it produces |
| Request        | at most one, answerable by a link or a file: preprint, code, poster...                      |
| Offer          | material the sender holds on the presenter's problem                                        |

Every constraint on the form applies as for the [message owed to a poster visitor](https://github.com/esther-poniatowski/geonexus/blob/6c15eea47695b3ee0ff55162e05a503485c81e4f/docs/practice/networking/poster-visitor-follow-up.md), with two changes:

- The subject line names the recipient's poster rather than the sender's.
- The message carries one request at most, for material that is not publicly available and that a link or an attachment discharges. 

> [!TIP] 
> Reserve a request for a discussion, a call, or a reading to a later message. 
> This cap rests on the asymmetry: the recipient has already supplied the poster, so the sender cannot ask for additional work without a prior discussion.

Exceptions:

- a request the conversation already agreed, which discharges a commitment rather than creating one;
- a discussion the presenter proposed;
- the question on the recipient's work, which is the content of the message rather than a request.

## Filing the outputs

- The trace joins the note for that poster session under `conferences/`.
- The presenter's profile is filed under `contacts/`, where [each exchange is recorded with the opening put to them and the reply](https://github.com/esther-poniatowski/geonexus/blob/6c15eea47695b3ee0ff55162e05a503485c81e4f/docs/rules/contact-profiles.md).
- Each work cited on a poster is registered in the reference library once transcribed.
- The outputs under `exchanges/` follow the [exchange filing rules](https://github.com/esther-poniatowski/geonexus/blob/6c15eea47695b3ee0ff55162e05a503485c81e4f/docs/rules/organization.md#scientific-exchanges).
