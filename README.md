# Self-Affirmed Refactoring (SAR)

Website and datasets of the Self-Affirmed Refactoring project by the SMILEVO research group.

**Website:** https://smilevo.github.io/self-affirmed-refactoring/

## What is self-affirmed refactoring?

Self-affirmed refactoring (SAR) refers to developers documenting their own
refactoring activities, for example in commit messages, issues, and code
reviews. This documentation sheds light on why developers refactor, how they
do it, and what the consequences are, as described by the code authors themselves.

The project studies SAR across commit messages, code review, and related
artifacts. Papers, preprints, and dataset links are listed on the
[project website](https://smilevo.github.io/self-affirmed-refactoring/).

## Repository layout

| Path | Contents |
|---|---|
| `index.html` | Main page of the website (publication list) |
| `<VENUE><YY>_index.html`, `<VENUE><YY>_Experiment.html` | One page per paper (e.g. `ASE20`, `ESEM19`, `JSS19`, `MSR24`), with experiment and dataset details |
| `CaseStudies.html`, `CaseStudy1-5.html` | Case study pages |
| `commit_*.csv`, `pattern.csv` | Commit-message datasets (see below) |
| `Data/` | Additional datasets, scripts, SQL files, and supporting material used by the papers |
| `GPT-refactoring/` | Materials for the ChatGPT refactoring study |
| `refactoring-review/` | Materials for the refactoring code review studies |
| `Preprint/`, `ESEM_Manuscript.pdf`, `IWoR_Manuscript.pdf` | Paper preprints |
| `Images/`, `css/`, `js/` | Website assets |
| `_config.yml` | Jekyll / GitHub Pages configuration |

## Datasets

| File | Contents |
|---|---|
| `commit_with_refactor_keyword.csv` | Commit messages containing the keyword "refactor" |
| `commit_without_keyword_refactor.csv` | Commit messages without the keyword "refactor" |
| `commit_InternalQA.csv` | Commit messages (single `Commit message` column) |
| `commit_InternalQA_Refactorings.csv` | Refactoring commits with columns `AppURL`, `RefCommitID`, `Quality Attribute`, `Refactoring` |
| `commit_ExternalQA.csv` | Commit messages (single `Commit message` column) |
| `commit_CodeSmell.csv` | Commit messages (single `Commit message` column) |
| `pattern.csv` | Patterns file (`id`, `value` columns) |

The `Data/` folder contains further files, including the `*_update.csv`
versions of the commit datasets, manual classifications, and replication
scripts. Each paper's page on the website describes which files it uses and how
the data was collected.

## Running the website locally

The site is a static Jekyll site deployed with GitHub Pages.

```bash
gem install bundler jekyll
jekyll serve
```

Then open http://localhost:4000/self-affirmed-refactoring/.

## Citation

If you use the datasets or findings, please cite the relevant paper listed on
the [project website](https://smilevo.github.io/self-affirmed-refactoring/).
Each publication entry there links to the preprint and the publisher's page
with full citation details.

## Licenses

| Content | License |
|---|---|
| Code and website (HTML, CSS, JS) | [MIT](LICENSE) |
| Datasets (CSV files, `Data/`) | [CC BY 4.0](LICENSE-DATA.md) |
| Papers and preprint PDFs | Copyright of the respective publishers/authors; see each publisher's terms |

## Contact

Contact details for the lead researchers are on the project website.
