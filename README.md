# Lundquist Research Group — prototype

## Publish
1. Unzip the archive. Open the repository on GitHub and choose Add file > Upload files. Upload the CONTENTS of this folder, not the enclosing folder. For folders, GitHub Desktop is recommended: clone your repository, copy the contents into the clone, commit, then push.
2. In Settings > Pages select Deploy from a branch, main, / (root), Save.
3. Check Actions for build results and visit https://julielundquist.github.io/ (adjust _config.yml if your username differs).

## Update content
Edit Markdown files with the GitHub pencil icon and commit. Research cards are in _data/research.yml; navigation in _data/navigation.yml. Add people to _data/people.yml. For publications replace [] in _data/publications.yml with entries like the following (example only):

```yaml
- year: 2026
  title: "Paper title"
  authors: "Author names"
  journal: "Journal name"
  doi: "https://doi.org/your-doi"
  topic: "Wind energy"
```

Create news in _posts/YYYY-MM-DD-title.md with front matter (layout: default, title: Your title) between triple dashes, followed by the news text. The home page updates automatically. Do not publish private information in a public repository.

## Prototype limitations
No actual research imagery, full publication list, alumni directory, CV or news archive has been imported. Research themes and mission are proposed copy. Verify all content before public launch. The site uses standard Jekyll/Liquid; a live GitHub build has not been tested. Keep the existing JHU site live during migration.
