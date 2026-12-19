# Synedrion

Synedrion structures participation in scientific conferences around research objectives.

## Overview

A research objective guides the choice of a conference and its talks or posters. After the event, the same objective guides the review of notes and references.

In the documented workflow, the researcher uses the program to shortlist talks and posters. The shortlist records the reason for each choice. At the event, notes capture results from talks and exchanges with presenters. During review, the researcher retains material for future reference. The record can also describe an intended use.

## Available today

- **Manual workflow.** Procedures cover program screening, live capture, and review of talks and visited posters. The package includes Markdown templates for sessions and posters. [Workflow documentation](docs/workflow/_index.md)
- **YAML talk records.** Each talk record identifies its edition and can hold the official program link and the published abstract. The record also holds live notes, retained items, and planned or completed uses. [Talk schema](specs/schemas/records/talk.schema.yaml) · [Talk examples](specs/examples/talks)

## Planned capabilities

- **Conference inventory and planning.** Compare recurring series and individual editions by topic or audience. Edition records will hold the organizer’s dates and deadlines and link to the program. Filter editions by date and deadline. Rank conferences for a project, manuscript, or research question and give a reason for each rank. Use the organizer’s dates to plan submission and registration.
- **Program and capture.** Generate the event index from its edition record. Build a program from supplied talk and poster lists, with source links and abstracts when available. Group the shortlist by session. Generate YAML records for selected talks and open poster records from the shortlist or the original program.
- **Poster visits and event closure.** Create searchable records of visited posters, cited works, and follow-up. Flag photographs for deletion once the record or abstract page preserves their content. Keep a crop of each figure without a textual counterpart. Delete flagged photographs only with the researcher’s approval. Check the event index and unresolved tasks before closure. [Visited-poster procedure](docs/workflow/poster-post-visit-processing.md)

[Development backlog](TODO.md)

## Installation

Install from a local checkout. Run `synedrion info` to print the package version and platform. [Installation guide](docs/guide/installation.md)

## Documentation and contributing

- [Documentation index](docs/index.md)
- [Contribution guide](CONTRIBUTING.md)

## License

[GNU General Public License, version 3](LICENSE)
