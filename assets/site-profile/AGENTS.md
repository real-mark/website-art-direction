# Maintain this website

- Update confirmed client facts in `site-profile.json`. Add new client fields there before you use them in a page. Set `status` to `draft` when work needs review. Keep credentials and private notes outside this profile.
- Edit pages and approved public assets in `site/`. Use `{{site:identity.name}}` for visible text and `{{site:url:contact.phoneUrl}}` for a quoted link attribute. Use text bindings in HTML text or quoted ordinary attributes. Use URL bindings for `href` and `src`. Keep bindings out of script, style, event attributes, and raw markup. Reuse the same field at each occurrence.
- Run `python build-site.py --preview`. Open `preview/index.html` and verify mobile layout, links and the core task. Do not edit generated files.
- Set `status` to `ready` after approval. Run `python build-site.py`. Check `dist/index.html`. Publish only the generated output after authorization. Do not put a Git checkout in `dist/`. Use a separate publish checkout or deploy from a build artifact.
- If a build fails, correct the source and run it again. If an interrupted process leaves `.dist.build-lock` or `.preview.build-lock`, verify that no build is running before removing that empty lock folder. The next run recovers an interrupted swap.
- Add project-specific notes here for layout, source files, approved providers and checks. Keep this file in the working project.
