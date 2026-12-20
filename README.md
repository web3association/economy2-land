# Land

The [table of contents](navigation.md) lists the pages in reading order.
Each page in [content](content/) has a single H1 title and, where useful,
a short YAML description. [Topic metadata](topic.yaml) identifies Land
within Economy2.

## Editing

- Edit Markdown on a branch from `main`. Link to neighbouring pages by
  relative path including the `.md` extension.
- List each page once in `navigation.md` with its H1 as the label.
- Put images in `assets/images/` and reference them using relative Markdown
  image links. Include alternative text for informative images.
- Separate paragraphs and headings with an empty line. The exporter adds
  GitBook spacers and maps `overview.md` to the GitBook `README.md`.
- Keep redirects, branding and site settings in `publishing/`. Mintlify
  navigation is generated from the table of contents.

## Checking both sites

The pull request workflow checks navigation, relative page links, images,
GitBook spacing and Mintlify generation and style. Download the `land-sites`
artifact to inspect both complete outputs, including GitBook's hidden files.

To build locally, use Python 3.11 and a checkout of
[docs-tooling](https://github.com/web3association/docs-tooling) at the
revision pinned in [the workflow](.github/workflows/docs-check.yml).
Choose an output directory that does not already exist.

```sh
PYTHONPATH=/path/to/docs-tooling python3.11 scripts/build.py build
```

## Publishing

After a successful build on `main`, GitHub Actions pushes changed outputs
together to `publish/gitbook` and `publish/mintlify`. Each generated commit
records its source revision. The workflow can also be run manually on `main`.
Use the root of each branch as the corresponding site's publishing directory.

Keep both branches output-only. Disable edits from the hosted editors.
A branch tip with an unexpected commit subject stops publication so that
any external edits can be reviewed and reconciled with the Markdown source.
