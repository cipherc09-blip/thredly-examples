# thredly-examples

> Ready-to-run code examples for [thredly](https://thredly.dev) — the Threads & Instagram data API.

[![thredly](https://img.shields.io/badge/API-thredly.dev-B9FF66?style=flat-square&labelColor=191A23)](https://thredly.dev)
[![License: MIT](https://img.shields.io/badge/License-MIT-191A23?style=flat-square)](LICENSE)

## Prerequisites

- An API key from [thredly.dev](https://thredly.dev)
- Set `THREDLY_API_KEY` as an environment variable

```bash
export THREDLY_API_KEY=your-api-key-here
```

## Examples

| Example | Language | Description |
|---------|----------|-------------|
| [basic-user-profile](typescript/basic-user-profile.ts) | TypeScript | Resolve username → fetch full user profile |
| [fetch-user-posts](typescript/fetch-user-posts.ts) | TypeScript | Paginated post collection with cursor loop |
| [search-threads](typescript/search-threads.ts) | TypeScript | Search top, recent, and profile results |
| [basic_user_profile](python/basic_user_profile.py) | Python | Resolve username → fetch full user profile |
| [bulk_data_collection](python/bulk_data_collection.py) | Python | Collect all posts and export to CSV |
| [pandas_analysis](python/pandas_analysis.py) | Python | Load posts into pandas and analyze engagement |
| [quickstart](curl/quickstart.sh) | cURL | Get user info and search in one script |
| [pagination](curl/pagination.sh) | cURL | Cursor-based pagination loop |
| [research-template](jupyter/research-template.ipynb) | Jupyter | Complete research workflow notebook |

## Setup

### TypeScript

```bash
cd typescript
npm install
npx ts-node basic-user-profile.ts
```

### Python

```bash
cd python
pip install -r requirements.txt
python basic_user_profile.py
```

### cURL

```bash
cd curl
chmod +x quickstart.sh
./quickstart.sh
```

### Jupyter

```bash
cd jupyter
pip install jupyter pandas matplotlib requests
jupyter notebook research-template.ipynb
```

## API Base URL

All examples use `https://thredly.dev/api` as the base URL.

## Links

- [thredly.dev](https://thredly.dev) — API documentation and sign-up
- [threads-api-client](https://github.com/cipherc09-blip/threads-api-client) — Official TypeScript SDK
- [threads-connect](https://github.com/cipherc09-blip/threads-connect) — Session management tool

## License

MIT — see [LICENSE](LICENSE)
