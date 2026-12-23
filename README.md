# Bioinformatics Algorithms Practice

Rosalind Bioinformatics Stronghold problems solved in standard-library Python,
worked in order from the foundational problems upward.

## What this is

Implementations of the algorithms underlying tools I currently use as black
boxes — sequence comparison, consensus from an alignment, motif location — written
from the problem statement rather than by calling a library that already solves
it. The point is implementing the algorithm, not producing an answer: using
`Bio.pairwise2` for an alignment problem would defeat the exercise.

## What this is not

Not original research — see
[`egfr-integrative-proteogenomics`](https://github.com/Afraim10/egfr-integrative-proteogenomics)
for that. Not a complete Rosalind run-through, and not a curated thematic
selection either: an earlier version of this README described a curated subset
organised by theme, which turned out not to work, because Rosalind generates a
fresh random dataset per problem per user and those datasets could not be
carried into a pre-chosen set. The approach changed to solving in order from the
basics. This README now describes what the repository actually contains.

## Constraint

Python standard library only. No Biopython, no NumPy, no third-party packages.
Each solution reads its own `rosalind_*.txt` dataset from the working directory;
those datasets are user-specific and are not committed.

## Structure

| Folder | Solved so far |
|---|---|
| `foundational-sequence-analysis/` | Counting DNA nucleotides (DNA), transcription (RNA), reverse complement (REVC), GC content (GC), point mutations (HAMM), Mendel's first law (IPRB), rabbits and recurrence relations (FIB), mortal Fibonacci rabbits (FIBD), RNA translation (PROT) |
| `sequence-alignment/` | Consensus and profile (CONS) |
| `string-algorithms/` | Finding a motif in DNA (SUBS) |

Eleven problems as of December 2026. Folders are created when the first problem
in that area is solved, so this table is the structure — there are no empty
directories standing in for future work.

## Where this is heading

Intent, not structure. These areas are planned rather than present, and will
appear in the table above as they are actually solved:

- Alignment proper — edit distance, global/local/affine-gap — as the logic
  inside MUSCLE and BLAST (Bioinformatic Methods I/II)
- Genome assembly — k-mer composition, de Bruijn graphs (JHU Genomic Data
  Science, UCSD Bioinformatics Honors Track)
- Phylogenetics — tree combinatorics, Newick distances (EGFR capstone Module 7)
- Peptide inference from mass spectra — the algorithmic core of MaxQuant and
  DIA-NN, ahead of Phase 3 proteomics

## Status

Ongoing, added to irregularly alongside the main roadmap. This is maintenance
practice, not a scheduled deliverable.

## Related

- [`protein-python-foundations`](https://github.com/Afraim10/protein-python-foundations)
  — biology-themed Python practice built alongside CS50P
- [`protein-r-foundations`](https://github.com/Afraim10/protein-r-foundations)
  — the R equivalent
- [`egfr-integrative-proteogenomics`](https://github.com/Afraim10/egfr-integrative-proteogenomics)
  — the flagship project these feed into
