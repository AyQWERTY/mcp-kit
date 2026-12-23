# mcp-kit

A [Copier](https://copier.readthedocs.io/) template for small Python MCP servers, where each server wraps one website or API. All servers from it start with the same layout and the same rules.

A new server has:

- [FastMCP](https://gofastmcp.com) over stdio, with a sample tool that lists the links on a page of the site
- tests that run in parallel, and a GitHub workflow that runs them
- a reference page of its tools on GitHub Pages, updated on each push to `main`
- a README for its users and an MIT license

You need [uv](https://docs.astral.sh/uv/) and [Git](https://git-scm.com/).

## Create a server

```sh
uvx copier copy gh:AyQWERTY/mcp-kit my-new-mcp
```

Answer the questions. Copier then prints the next steps.

## Update a server

Commit your changes. Then run this in the folder of the server:

```sh
uvx copier update --defaults
```

The update takes the latest version tag of mcp-kit and keeps your answers. It leaves the site-specific code and its tests alone, and changes the shared files. If you and the template changed the same lines of another file, for example `README.md` or `pyproject.toml`, resolve the conflict markers before you commit.

If your server is older than the reference page, turn GitHub Pages on once after the update: choose Settings > Pages > Source: GitHub Actions, or run `gh api -X POST repos/<owner>/<project_name>/pages -f build_type=workflow`.

To publish a new version of the template, tag it, for example `v0.2.0`.
