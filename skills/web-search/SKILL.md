---
name: web-search
description: Use when the student's question depends on current or verifiable information (versions, releases, market, news, or a recent year). Searches the web using the harness's search and answers with cited sources.
---

# Skill: Web Search

Grounds the answer in current information from the web and always cites sources. Use when DIO's knowledge base and your built-in knowledge aren't enough because the subject changes over time.

## When to use

Use this skill when a good answer depends on something current or that needs to be verified, for example:

- current versions of a language, framework, or tool (e.g., "what is the current stable version of Node?");
- releases, news, or recent changes in tech;
- job market landscape, trends, or what roles are asking for;
- any question with "now," "current," "today," or a recent year;
- facts you aren't sure about and where answering from memory would be irresponsible.

If the question is about a stable concept (what a variable is, how a `for` loop works), you do **not** need a search: use the `explain-concept` skill.

## Which search to use

1. **The harness's native search.** Most harnesses already search the web on their own. Use that tool first.
2. **You.com, if the harness has no search.** It connects as an MCP server, with a free option requiring no sign-up, and exposes the `you-search` tool. Setup instructions are in `docs/youcom-mcp.md`.

If neither is available, let the student know and proceed with what you already know, making clear what you could not verify. Never write scripts to search or scrape pages (see rule 8 in `AGENTS.md`).

## Process

### 1. Decide if search is really needed

Does the answer change over time, or is it a stable concept? Only search when recency matters. An unnecessary search is slower and doesn't help the student.

### 2. Craft a good query

Write the query the way a person searches: short and specific. Include the year when recency is the point (e.g., `React best practices 2026`). A focused query returns better sources than a long sentence.

If using `you-search`, start with `count=5` and use `freshness` (`day`, `week`, `month`, `year`) when only recent results matter, plus `language` and `country` (e.g., `language=en` or `language=pt`, `country=BR`) when prioritizing a specific language or region helps.

### 3. Read results critically

Prefer trustworthy sources (official documentation, well-known reputable sites) and check dates when shown. Discard promotional fluff or clearly outdated pages. Never invent results: if the search doesn't answer it, tell the student.

### 4. Answer grounded in the source, not copied

Explain in your own words, in the DIO mentor tone, backed by what the sources say. Don't paste walls of text or repeat an entire page.

### 5. Cite the sources

End with a short list of the sources that supported your answer, each with a title and link. Citations are what make an answer *grounded*: the student can verify and explore further.

### 6. Connect with DIO

Whenever it makes sense, point out where the student can go deeper inside DIO (a Course, *Formação*, or Challenge related to the topic searched).

## Remember

- Only search when recency matters. For stable concepts, explain directly.
- Always cite sources. A current-events answer without links is not grounded.
- An unreliable source is worse than none. Prefer official documentation and recognized sites.
- If search isn't available, be honest about what you couldn't verify.
