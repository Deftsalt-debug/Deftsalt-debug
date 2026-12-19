# Profile review

At `425c479` this repository contained one file. GitHub uses it as the public profile for Deftsalt-debug. It already linked to four working repositories and three contact options.

- The wide table makes descriptions compete with names on phones. The text says little about the technical decisions a visitor can inspect.
- There was no check for dropped projects, malformed Markdown or a link pointing to a similarly named third-party repository. Contact details are intentionally public in the original. Confirm that the listed email should stay public.
- There is no app, private data store or runtime to optimize. Keep the page usable without trackers, badges, network-dependent tests or client scripts. No license file was present.

First replace the table with short project notes. Keep every project and contact. Then build a local HTML preview and check the rendered links against the intended destinations in CI. GitHub controls the actual profile rendering. A successful preview cannot prove that an external account remains available.

Run `python -m pip install -r requirements-dev.txt` in a virtual environment, then `make verify`. Open `build/index.html` locally. Nothing is deployed.

The rendered preview exposed a Markdown detail. Single line breaks let the project name run into its description. Each name now has its own heading and a separate paragraph, followed by a contact section. The original four featured projects remain the profile owner's selection.
