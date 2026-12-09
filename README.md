# Self-Affirmed Refactoring (SAR)

Website and datasets of the Self-Affirmed Refactoring project by the SMILEVO research group.

**Website:** https://smilevo.github.io/self-affirmed-refactoring/

## What is self-affirmed refactoring?

Self-affirmed refactoring (SAR) refers to developers documenting their own
refactoring activities, for example in commit messages, issues, and code
reviews. This documentation sheds light on why developers refactor, how they
do it, and what the consequences are, as described by the code authors themselves.

## About this repository

This repository is a collection of **replication packages**, one for each
paper of the project. Each paper has its own page, data, and scripts, so cite
the paper that matches the package you use. Some packages are hosted
externally (Google Drive, SharePoint, or Google Sites); each paper's page links to them.

### Papers and replication packages

<!-- papers:start -->
| Paper | Venue | Replication package | Preprint |
|---|---|---|---|
| [On the Impact of Refactoring on the Relationship between Quality Attributes and Design Metrics](https://ieeexplore.ieee.org/document/8870177) | ESEM 2019 | [ESEM19_index.html](ESEM19_index.html) | [PDF](Preprint/ESEM19-preprint.pdf) |
| [Can Refactoring be Self-Affirmed? An Exploratory Study on How Developers Document their Refactoring Activities in Commit Messages](https://ieeexplore.ieee.org/document/8844429) | IWoR 2019 | [IWoR19_index.html](IWoR19_index.html) | [PDF](Preprint/IWoR19-preprint.pdf) |
| [How Do Developers Refactor Code to Improve Code Reusability?](https://www.springerprofessional.de/how-do-developers-refactor-code-to-improve-code-reusability/18643092) | ICSR 2020 | [ICSR20_index.html](ICSR20_index.html) | [PDF](Preprint/ICSR20_preprint.pdf) |
| [How We Refactor and How We Document it? On the Use of Supervised Machine Learning Algorithms to Classify Refactoring Documentation](https://www.sciencedirect.com/science/article/pii/S095741742030912X) | ESWA 2021 | [ESWA20_index.html](ESWA20_index.html) | [PDF](Preprint/ESWA20_preprint.pdf) |
| [Refactoring Practices in the Context of Modern Code Review: An Industrial Case Study at Xerox](https://ieeexplore.ieee.org/document/9401999) | ICSE 2021 | [ICSE21_index.html](ICSE21_index.html) | [PDF](Preprint/ICSE21-preprint.pdf) |
| [Toward the Automatic Classification of Self-Affirmed Refactoring](https://www.sciencedirect.com/science/article/pii/S016412122030217X) | JSS 2021 | [JSS19_index.html](JSS19_index.html) | [PDF](Preprint/JSS19-preprint.pdf) |
| [Mining and Managing Big Data Refactoring for Design Improvement: Are We There Yet?](https://www.taylorfrancis.com/chapters/edit/10.1201/9781003001188-9/mining-managing-big-data-refactoring-design-improvement-yet-eman-abdullah-alomar-mohamed-wiem-mkaouer-ali-ouni) | KMDDIS 2021 | [KMDDIS_index.html](KMDDIS_index.html) | [PDF](Preprint/KMDDIS19-preprint.pdf) |
| [On the Documentation of Refactoring Types](https://link.springer.com/article/10.1007/s10515-021-00314-w) | ASE Journal 2022 | [ASE20_index.html](ASE20_index.html) | [PDF](Preprint/ASEj21-preprint.pdf) |
| [Refactoring for Reuse: An Empirical Study](https://link.springer.com/article/10.1007/s11334-021-00422-6) | ISSE 2022 | [ISSE21_index.html](ISSE21_index.html) | [PDF](Preprint/ISSE21-preprint.pdf) |
| [Code Review Practices for Refactoring Changes: An Empirical Study on OpenStack](https://dl.acm.org/doi/pdf/10.1145/3524842.3527932) | MSR 2022 | [MSR22_index.html](MSR22_index.html) | [PDF](Preprint/MSR22-preprint.pdf) |
| [An Exploratory Study on Refactoring Documentation in Issues Handling](https://dl.acm.org/doi/pdf/10.1145/3524842.3528525) | MSR 2022 Mining Challenge | [MSR22MC_index.html](MSR22MC_index.html) | [PDF](Preprint/MSR22-preprint2.pdf) |
| [On the Use of Static Analysis to Engage Students with Software Quality Improvement: An Experience with PMD](https://ieeexplore.ieee.org/document/10172545) | ICSE 2023 | [ICSE23_index.html](ICSE23_index.html) | [PDF](Preprint/ICSE23-preprint.pdf) |
| [Behind the Scenes: On the Relationship Between Developer Experience and Refactoring](https://onlinelibrary.wiley.com/doi/abs/10.1002/smr.2395) | JSEP 2024 | [JSEP21_index.html](JSEP21_index.html) | [PDF](Preprint/JSEP21-preprint.pdf) |
| [How to Refactor this Code? An Exploratory Study on Developer-ChatGPT Refactoring Conversations](https://dl.acm.org/doi/abs/10.1145/3643991.3645081) | MSR 2024 | [MSR24_index.html](MSR24_index.html) | [PDF](Preprint/MSR24-preprint.pdf) |
| [ChatGPT for Code Refactoring: Analyzing Topics, Interaction, and Effective Prompts](https://doi.org/10.1109/CASCON66301.2025.00068) | CASCON 2025 | [CASCON25_index.html](CASCON25_index.html) | [PDF](Preprint/CASCON25-preprint.pdf) |
| [An Empirical Study on the Impact of Code Duplication-aware Refactoring Practices on Quality Metrics](https://www.sciencedirect.com/science/article/pii/S0950584925000266) | IST 2025 | [IST25_index.html](IST25_index.html) | [PDF](Preprint/IST25-preprint.pdf) |
| [Deciphering Refactoring Branch Dynamics in Modern Code Review: An Empirical Study on Qt](https://www.sciencedirect.com/science/article/abs/pii/S0950584924002015) | IST 2025 (Qt) | [IST24_index.html](IST24_index.html) | [PDF](Preprint/IST24-preprint.pdf) |
<!-- papers:end -->

### Adding a paper

Each paper is one file in `_papers/` (front matter plus an optional description).
After adding or editing one, run `python3 scripts/build_metadata.py` (needs
PyYAML) to refresh the table above and `CITATION.cff`; `--check` verifies that
both are up to date.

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
scripts. See [`Data/README.md`](Data/README.md) for a description of every file. Each paper's page on the website describes which files it uses and how
the data was collected.

## Running the website locally

The site is a static Jekyll site deployed with GitHub Pages.

```bash
gem install bundler jekyll
jekyll serve
```

Then open http://localhost:4000/self-affirmed-refactoring/.

## Citation

Please cite the paper that corresponds to the replication package you use
(see the table above). Each paper's publisher page has the full citation
details. GitHub's "Cite this repository" button uses [`CITATION.cff`](CITATION.cff),
which cites this collection and lists all papers.

## Licenses

| Content | License |
|---|---|
| Code and website (HTML, CSS, JS) | [MIT](LICENSE) |
| Datasets (CSV files, `Data/`) | [CC BY 4.0](LICENSE-DATA.md) |
| Papers and preprint PDFs | Copyright of the respective publishers/authors; see each publisher's terms |

## Contact

Contact details for the lead researchers are on the project website.
