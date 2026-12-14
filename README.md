# Synedrion

Synedrion helps researchers choose where to submit or attend. The conference workflow helps researchers bring ideas from talks and posters into active projects.

## Overview

Which events can serve an active project? How can talks and posters inform the work?

A conference series record describes a recurring venue. An edition record identifies one event and its deadlines. The programme lists the talks and posters at that event. The source link shows where a result came from. A link to the project identifies where the result will inform the work.

### Status

The package provides talk and poster templates and a diagnostics command. Researchers can follow the [conference workflow](docs/workflow/_index.md) by hand.

## Target features

### Find and plan conferences

1. **Inventory conferences.** Describe recurring conferences and their editions in YAML. Filter the overview by topic, audience, or project. Narrow the results by date or deadline.
2. **Rank conferences for a piece of work.** Compare events by how well they serve a project, manuscript, or research question. Show the reason for each rank.
3. **Plan submissions and attendance.** Choose an edition to attend or submit to. To submit, link the work and select a track when applicable. Use the edition’s dates to plan when to submit or register.

### Work through an event

1. **Set up the event.** Create or open the YAML edition record and generate an index for navigating the event.
2. **Document the programme.** Record the talks and posters from a programme or poster list supplied by the researcher. Associate each entry with its source link and abstract when available.
3. **Screen the programme.** Select talks and posters that bear on active projects. Record why each talk or poster matters.
4. **Take notes at talks and posters.** Generate one YAML record per selected talk and one Markdown note per selected poster. Start additional notes on site as needed. Note details absent from the published sources. List the works discussed by the presenter. Add questions during or after the session.
5. **Process visited posters.** Use photographs and discussion notes to create searchable records of posters, their references, and any follow-up. Flag a photograph as eligible to discard once its contents appear in the record or on the abstract page. Keep a crop of each figure with no textual counterpart. Delete flagged photographs only if the researcher approves.
6. **Review the capture and close the event.** Select the material worth retaining. Classify the material retained from each talk. Link the retained items that serve a common use and state what they contribute. Check the event index and outstanding tasks before marking the event complete.

## Quick start

Install Synedrion from a local checkout using the [installation guide](docs/guide/installation.md). Use the diagnostics command to verify the setup.

```sh
synedrion info
```

## Documentation

The talk pilot keeps the programme link, optional abstract, retained items, use plans and outcomes, and live capture in one YAML file. Copy an [example talk record](specs/examples/talks) and validate it against the [talk schema](specs/schemas/talk.schema.yaml) using the Anagraphe addressing schema for item identifiers. The YAML examples cover on-site capture, review without retained items, a planned use, and one completed use alongside a pending use.

Use the same edition identifier for talks at the same event. Paste the published abstract when available. Write live notes in the capture field. Use the [record-closure procedure](docs/workflow/record-closure.md) to review the capture and record the items worth keeping. Keep cancelled talks in the programme only.

A migrated session can carry the host index metadata in `metadata` and the complete original note in `source_markdown`. Reading that YAML string gives the original Markdown, including frontmatter. Review captured notes before adding retained items or uses.

- [Documentation index](docs/index.md)
- [Development tasks](TODO.md)

## Contributing

The [contribution guide](CONTRIBUTING.md) covers the development setup and the test command.

## License

[GNU General Public License](LICENSE), version 3.
