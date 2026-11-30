# Mintlify Starter Kit

Use the starter kit to get your docs deployed and ready to customize.

Click the green **Use this template** button at the top of this repo to copy the Mintlify starter kit. The starter kit contains examples with

- Guide pages
- Navigation
- Customizations
- API reference pages
- Use of popular components

**[Follow the full quickstart guide](https://starter.mintlify.com/quickstart)**

## AI-assisted writing

Set up your AI coding tool to work with Mintlify:

```bash
npx skills add https://mintlify.com/docs
```

This command installs Mintlify's documentation skill for your configured AI tools like Claude Code, Cursor, Windsurf, and others. The skill includes component reference, writing standards, and workflow guidance.

See the [AI tools guides](/ai-tools) for tool-specific setup.

## Development

This repo pins the [Mintlify CLI](https://www.npmjs.com/package/mint) in `package.json`. From the repo root, install it once:

```
npm install
```

Then start the local preview:

```
npm run dev
```

View your local preview at `http://localhost:3000`.

Before you push, check your changes:

```
npm run validate
npm run broken-links
```

> **Note:** Use `npm install` instead of `npm i -g mint`. The repo's `package.json` forces a newer version of the `sharp` image library, which Windows on ARM machines need. A global install skips that override and fails with `Could not load the "sharp" module`.

### Updating the V2 API spec

1. Replace `api-reference/v2/openapi.json` with the new export.
2. Run `npm run prepare-v2-spec`. This sets the production server URL and deletes staff-only endpoints from the file, so they never reach this public repo. To change which endpoints are removed, edit the list in `scripts/prepare-v2-spec.py`.
3. Run `npm run validate` and preview the result with `npm run dev`.

## Publishing changes

Install our GitHub app from your [dashboard](https://dashboard.mintlify.com/settings/organization/github-app) to propagate changes from your repo to your deployment. Changes are deployed to production automatically after pushing to the default branch.

## Need help?

### Troubleshooting

- If your dev environment isn't running: Run `mint update` to ensure you have the most recent version of the CLI.
- If a page loads as a 404: Make sure you are running in a folder with a valid `docs.json`.
- If the preview doesn't reflect changes to an OpenAPI spec: Stop the preview and run it on a different port, for example `npm run dev -- --port 3001`. Each port keeps its own build cache.

### Resources
- [Mintlify documentation](https://mintlify.com/docs)
