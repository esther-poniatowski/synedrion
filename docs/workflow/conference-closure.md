---
role: procedure
status: wip
aliases: ["Conference closure"]
tags: []
purpose: "settles the records, the photographs and the task lists of an event, so that the event can be declared closed"
---

# Conference closure

An event is closed once each of its records is `stable` or `retired`. Its photographs, its index and its task lists are settled in the same pass.

## Sequence

1. Close every record of the event under the [record closure](record-closure.md).
2. Process the photographs of each poster session under the [procedure for visited posters](https://github.com/esther-poniatowski/geonexus/blob/6c15eea47695b3ee0ff55162e05a503485c81e4f/docs/practice/networking/poster-post-visit-processing.md), and delete each image that passes its discard test, once the researcher approves the deletion.
3. Give the folder of each poster session its screening note, or one sentence stating that no material was filed.
4. Check that the event index registers every record, and holds no raw capture.
5. Declare the researchers met in the `contacts` key of the event index, each with a [contact profile](https://github.com/esther-poniatowski/geonexus/blob/6c15eea47695b3ee0ff55162e05a503485c81e4f/docs/rules/contact-profiles.md).
6. Move each pending act into the task list fixed by the [constraints on the outputs](record-closure.md), and close the tasks made obsolete by the closure.
7. Move the event index to `stable`.

> [!TIP] Synthesis across events
> A synthesis note is written only when comparing several events yields a result absent from each of their records. Otherwise, the event index remains the only summary of an event.
