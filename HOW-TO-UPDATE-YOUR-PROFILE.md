# Update your researcher profile

1. Fork the public group repository (or use a branch if you have permission).
2. Edit only your `_people/<person-id>.md` file and add your media in `assets/profiles/<person-id>/`.
3. Keep `layout`, `person_id` and `permalink` unchanged. Edit the Markdown below the second `---` line. Your name, portrait, position, short bio and contact details come from `_data/people.yml`; request corrections from Julie.
4. Submit a pull request to the group repository for review. Do not commit unpublished or confidential results, personal data, or media without permission. A public fork is public even before review.

## Example content

```markdown
## About me

Describe your background and interests.

## Current research

Explain your scientific question and approach.

![Descriptive alt text](/assets/profiles/martin-beshara/example.webp)

[Download my poster (PDF)](/assets/profiles/martin-beshara/poster.pdf)

## Presentations and awards

- Add your own verified accomplishments.
```

Replace the example paths with your own actual files. For a local MP4 video use:

```html
<video controls preload="metadata" playsinline>
  <source src="/assets/profiles/martin-beshara/example.mp4" type="video/mp4">
  <track kind="captions" src="/assets/profiles/martin-beshara/example.vtt" srclang="en" label="English">
</video>
```

Use small web-optimized images and videos; link to externally hosted large videos. Supply captions or a transcript. Optional front matter keys: `cv` (local PDF path), `scholar`, `orcid`, `github` (full HTTPS URLs). Themes use the IDs `wind-energy`, `boundary-layer`, `multiscale-modeling`, `extreme-weather`, `urban-coastal`. Scientific AI is not active. Publications may be manually linked in Markdown; automatic author matching is not enabled.

Do not add empty headings or sample links to your published page. Preview locally with Jekyll if installed; otherwise ask Julie to review the pull request.
