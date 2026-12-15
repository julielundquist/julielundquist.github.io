# Version 0.5.1 — Individual Researcher Profiles

Merge the contents of this ZIP into the repository root. Replace only the supplied files, not whole folders. Hidden underscore-prefixed directories are essential. Existing `_layouts/default.html` needs no change. Commit and push with GitHub Desktop. Check Actions for a successful Pages deployment and hard refresh.

Ten starter profiles are included. The initial theme assignments are editorial suggestions based on directory bios. All existing directory fields are preserved. The historical Miguel entry links to his current profile. No automatic publication attribution is enabled.

To add a profile, copy a starter Markdown file, assign a unique ASCII `person_id` and permalink, and add the same `profile_id` to the appropriate roster entry. To opt out, remove the `profile_id` and delete the corresponding Markdown file (or set `published: false` and verify the link disappears). When a student graduates, keep their ID and permalink and move their roster entry to the alumni group, updating position, year and destination. For multiple historical entries with the same ID, keep the preferred alumni record first if no current record exists.

Check desktop and mobile layouts, profile links, external links, theme links and portraits after deployment. Existing media paths are reused; no media files are replaced. Jekyll was not available for a local build.
