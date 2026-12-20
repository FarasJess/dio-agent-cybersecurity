# Connect You.com search (MCP)

The `web-search` skill uses your harness's built-in web search. **If your harness already searches the web, you don't need this guide.** It is for anyone using a harness without built-in search: in that case, **You.com** search connects through an **MCP** server (a standard way to connect tools to an agent, explained in the [Glossary](glossary.md)), providing the `you-search` tool without the agent having to run any scripts.

You connect it once. After that, the tool is available in every conversation.

## Recommended option for students: free, no sign-up

You.com offers a free MCP address (the *endpoint*) to try out, **no API key and no sign-up required**:

```
https://api.you.com/mcp?profile=free
```

This is enough for most study questions and is the recommended way to get started. It provides the `you-search` tool (web and news search, with language, country, and date filters).

## How to connect in your harness

The exact steps depend on your harness. The idea is always the same: register the endpoint above as an MCP server.

### Claude Code

In your terminal:

```bash
claude mcp add --transport http you-com "https://api.you.com/mcp?profile=free"
```

### Google Antigravity / other harnesses

Look for your harness's **MCP servers** settings and add an HTTP server pointing to `https://api.you.com/mcp?profile=free`. Your harness's official documentation shows where that setting lives.

## How to verify it worked

Once connected, the `you-search` tool appears in the agent's tool list. Ask something time-sensitive, like *"what is the current stable version of Node?"*, and see if the agent searches and answers with cited sources. If it searches and cites sources, the `web-search` skill is ready to use.

## Need more features?

Beyond the free option, You.com offers a plan with an API key that unlocks additional features (such as full-page content extraction and deep research) and higher limits. Authentication for that plan is handled directly by You.com. Check the official documentation for up-to-date setup instructions:

- Platform and keys: https://you.com/platform/api-keys
- API/MCP documentation: https://you.com/docs

> Security: if you ever use an API key, it is personal. Keep it only in an environment variable (for example `YDC_API_KEY`), never inside versioned files or commits. If it leaks, generate a new one at https://you.com/platform/api-keys.
