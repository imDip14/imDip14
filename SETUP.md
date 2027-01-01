# Setup

1. Create a **public** repository named exactly like your GitHub username.
2. Edit `CONFIG` at the top of `build.py`, then run `python3 build.py`. This replaces your name, text, projects, skills and links everywhere, including inside the banner. Make text changes there, because rebuilding overwrites `README.md`.
3. Upload everything, including the hidden `.github` folder. `git push` is the most reliable way.
4. In the repository, open **Actions → Update profile → Run workflow**. It then runs daily.

If the push step fails with a permission error: **Settings → Actions → General → Workflow permissions → Read and write**.

## Replacing placeholders
- Skills: put icon ids in `proficient` and `learning`, e.g. `["js", "git"]`. Leave out anything you don't use.
- Projects: fill in the six fields. Leave a URL empty to hide that link.
- Links: fill in the URL, or your address for Email. Delete any entry you don't want.
- Check the `intro`, `typing` and terminal (`TERM`) wording sounds like you.

## Good to know
- Statistics cover what the workflow's token can see, mainly public activity.
- Stats and the contribution graph are saved in your repository, so a failed run keeps the last good copy.
- Tech and social icons load from skillicons.dev. Their alt text and the written skill names remain if it is down.
- Trophies are left out to avoid depending on another hosted service.
