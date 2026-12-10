# Evidence

For information, all three teachers we had during the tutorial approved this new structure: instead of separate checkpoint folders, each student puts all their files in their own folder.

This directory stores individual MarketPulse checkpoint evidence.

The single source of truth for all evidence requirements is:

```text
docs/04_CHECKPOINTS_AND_EVIDENCE.md
```

That document defines the official filenames, required screenshots, optional evidence, individual README content, live validation principles and security rules.

Do not create a parallel evidence specification in this directory.

## Directory convention

Each student has one folder named after them, and the evidence for all checkpoints goes directly inside it:

```text
evidence/
├── <student-folder>/
│   ├── README.md
│   ├── 01_terminal_python.png
│   ├── 02_git_status_log.png
│   ├── 03_branch_merge.png
│   ├── 01_pull_request.png
│   ├── 02_code_review.png
│   ├── 03_yahoo_market_data.png
│   ├── 04_instrument_benchmark.png
│   ├── 01_final_market_data.png
│   ├── 02_dash_dashboard.png
│   ├── 03_final_pull_request.png
│   └── 04_reproducible_run.png
└── ...
```

The official filenames from the canonical document are kept unchanged. They never collide across Checkpoints A, B and C, so all the files can live in the same folder.

The folder contains a single `README.md`, with one short section for each checkpoint, following the model given in the canonical document. The filenames listed in it must exactly match the files in the folder.

Each student only edits their own folder.

## Important

Evidence is collected only for:

- Checkpoint A;
- Checkpoint B;
- Checkpoint C.

Do not add screenshots for every TD.

Screenshots complement:

- Git history;
- Pull Requests;
- reviews;
- execution;
- explanation.

They do not replace those elements.

## Security

Before committing any evidence, inspect it carefully.

Never expose:

- passwords;
- API keys;
- access tokens;
- SSH private keys;
- Bloomberg credentials;
- cloud credentials;
- payment information.

For exact filenames and validation criteria, always return to:

```text
docs/04_CHECKPOINTS_AND_EVIDENCE.md
```
