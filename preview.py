"""Check the profile as Markdown and build a local, script-free preview."""

from pathlib import Path
from markdown_it import MarkdownIt

PROJECTS = {
    "TaskTracker",
    "campus-loops",
    "challan-jaanch",
    "Openenv_Support_ticket-sim",
}
CONTACTS = {
    "mailto:kp0301@outlook.com",
    "https://linkedin.com/in/krishpurohit",
    "https://instagram.com/deft_salt",
}


def render(markdown: str) -> str:
    parser = MarkdownIt("commonmark", {"html": False})
    env: dict[str, object] = {}
    tokens = parser.parse(markdown, env)
    if sum(token.type == "heading_open" and token.tag == "h1" for token in tokens) != 1:
        raise ValueError("Expected one profile title")
    links = []
    for block in tokens:
        for token in block.children or []:
            if token.type == "image":
                raise ValueError("Profile must work without remote images")
            if token.type == "link_open":
                links.append(str(token.attrGet("href")))
    expected = CONTACTS | {
        f"https://github.com/Deftsalt-debug/{name}" for name in PROJECTS
    }
    if sorted(links) != sorted(expected):
        raise ValueError(
            "Check for missing, duplicate or unexpected project and contact URLs"
        )
    return str(parser.renderer.render(tokens, parser.options, env))


if __name__ == "__main__":
    body = render(Path("README.md").read_text(encoding="utf-8"))
    Path("build").mkdir(exist_ok=True)
    Path("build/index.html").write_text(
        '<!doctype html><html lang="en"><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        "<title>Krishnendu Purohit</title>"
        "<style>body{font:1.1rem/1.6 system-ui;max-width:42rem;margin:auto;padding:1rem}</style>"
        f"<main>{body}</main></html>",
        encoding="utf-8",
    )
