# AutoZone AI Agent

A lightweight Python AI agent that searches AutoZone products, fetches product details, and generates a user-facing HTML results page.

## What this project does

This project combines:

- **PydanticAI** for the agent loop
- **OpenAI model access** for reasoning and response generation
- **SERP API / AutoZone search endpoints** for product discovery
- **Custom tools** for:
  - searching AutoZone
  - fetching product details by SKU/product ID
  - writing a final HTML file

The agent is prompted to act as an **AutoZone product recommendation assistant** and is required to produce a **light-themed HTML output** with images and sliders when multiple results are involved.

## Project status

This is an **early-stage prototype**.

The core flow is implemented and sample outputs are present in the repo, but there are a few rough edges:

- `README.md` was previously empty
- `pyproject.toml` only declares `pydantic-ai`, while the code also imports:
  - `requests`
  - `python-dotenv`
- error handling returns `{"status": "success"}` even on failures in `AutozoneService._handleError`
- there are no formal automated tests under `tests/`; the repo includes a script-style tool test instead
- the CLI prompt currently includes the script path because it uses `" ".join(sys.argv)` instead of `" ".join(sys.argv[1:])`

## Repository structure

```text
auto_zone_ai_agent/
├── auto_zone_ai_agent/
│   ├── agents/
│   │   └── autozone_ai_agent.py
│   ├── prompts/
│   │   └── autozone_system_prompt.py
│   ├── services/
│   │   ├── autozone_service.py
│   │   └── base_http_client.py
│   ├── tools/
│   │   └── autozone_tools.py
│   ├── app.py
│   └── test_autozone_tools.py
├── camry_2021_se_maintenance_autozone.html
├── jeep_wrangler_2021_battery_recommendations.html
├── test_product_details.json
├── test_search_oil_filter.json
├── pyproject.toml
└── README.md
```

## Architecture overview

### 1. Entry point
**File:** `auto_zone_ai_agent/app.py`

- reads the command-line prompt
- starts the async agent flow
- streams model output to stdout

### 2. Agent definition
**File:** `auto_zone_ai_agent/agents/autozone_ai_agent.py`

- loads environment variables
- creates a `pydantic_ai.Agent`
- uses model: `openai:gpt-5.5`
- registers custom tools from `getTools()`
- streams the final response

### 3. System prompt
**File:** `auto_zone_ai_agent/prompts/autozone_system_prompt.py`

The agent is instructed to:

- recommend AutoZone products
- use search results first
- use the `sku` from search results for detail lookup
- generate a beautiful HTML page
- use images / slides for multiple results
- use a light theme
- **always call `writeHTML`**

### 4. Tool layer
**File:** `auto_zone_ai_agent/tools/autozone_tools.py`

Exposes three tools to the model:

- `searchAutozone(query)`
- `getProductDetails(productId)`
- `writeHTML(htmlStr, fileName)`

### 5. Service layer
**File:** `auto_zone_ai_agent/services/autozone_service.py`

Handles SERP-style requests for:

- AutoZone search (`engine=autozone`)
- AutoZone product details (`engine=autozone_product`)

### 6. HTTP client
**File:** `auto_zone_ai_agent/services/base_http_client.py`

A very small wrapper around `requests.get(...)` that:

- builds the URL using `baseURL`, endpoint, and query parameters
- raises on HTTP errors
- returns parsed JSON

## End-to-end flow

```text
User prompt
   ↓
PydanticAI agent
   ↓
searchAutozone(query)
   ↓
SERP / AutoZone search API
   ↓
getProductDetails(sku)
   ↓
SERP / AutoZone product API
   ↓
Agent composes recommendation + HTML
   ↓
writeHTML(html, fileName)
```

## Environment variables

The repo expects a `.env` file with these keys:

```env
OPENAI_API_KEY=
SERP_API_KEY=
SERP_BASE_URL=
```

### Meaning

- `OPENAI_API_KEY`: used by the OpenAI-backed PydanticAI model
- `SERP_API_KEY`: used for the AutoZone SERP requests
- `SERP_BASE_URL`: base URL for the SERP API service

## Installation

### Option 1: with Poetry

```bash
poetry install
```

Because the current `pyproject.toml` is incomplete, you may also need:

```bash
poetry add requests python-dotenv
```

### Option 2: with pip

```bash
pip install pydantic-ai requests python-dotenv
```

## How to run

From the repository root:

```bash
python auto_zone_ai_agent/app.py recommend a battery for a 2021 Jeep Wrangler
```

or:

```bash
python auto_zone_ai_agent/app.py maintenance parts for a 2021 Toyota Camry SE
```

## Sample outputs already in the repo

Generated or example artifacts include:

- `camry_2021_se_maintenance_autozone.html`
- `jeep_wrangler_2021_battery_recommendations.html`
- `test_search_oil_filter.json`
- `test_product_details.json`

These show the expected shape of:

- search results
- product detail payloads
- HTML output pages

## Tool behavior

### `searchAutozone(query)`
Returns a simplified list of products. The current implementation keeps only selected fields:

- `title`
- `reviews`
- `rating`
- `sku`
- `in_store_pickup`
- `price`

### `getProductDetails(productId)`
Returns the raw `product_results` payload, which may include:

- title
- part number
- brand
- reviews / rating
- description
- features
- specifications
- images
- categories
- price

### `writeHTML(htmlStr, fileName)`
Writes the final HTML string to disk and returns a success message.

## Example data shape

### Search result example

```json
{
  "title": "STP Cartridge Oil Filter P983",
  "reviews": 11,
  "rating": 4.0,
  "sku": "992113",
  "price": "$7.99"
}
```

### Product details include fields like

- `product_id`
- `title`
- `description`
- `features`
- `specifications`
- `images`
- `price`

## Known issues and improvement opportunities

### Dependency declaration
`pyproject.toml` currently does not list all imported runtime dependencies.

Recommended additions:

- `requests`
- `python-dotenv`

### CLI argument handling
In `auto_zone_ai_agent/app.py`:

```python
prompt = " ".join(sys.argv)
```

This includes the script name in the prompt. It should likely be:

```python
prompt = " ".join(sys.argv[1:])
```

### Error response shape
In `AutozoneService._handleError`, the returned payload says `status: success` even on exceptions.

### Logging
The project currently uses `print(...)` for tool logging. A structured logger would make debugging easier.

### Testing
There is a script file:

- `auto_zone_ai_agent/test_autozone_tools.py`

But there are no formal unit/integration tests with assertions.

### Typing and naming consistency
The code works as a prototype, but could be improved with:

- more Pythonic snake_case naming
- explicit return types
- dataclasses / Pydantic models for API responses
- better package-relative imports

## Suggested next steps

If you want to continue developing this project, good next improvements would be:

1. fix dependency declarations in `pyproject.toml`
2. fix CLI prompt parsing in `app.py`
3. correct error status handling
4. add test coverage for service and tool layers
5. validate HTML output filenames and output directory
6. add richer search filters:
   - vehicle
   - part category
   - price range
   - availability
7. add structured schemas for search/detail responses
8. support direct browser opening of generated HTML

## Minimal usage checklist

1. create `.env`
2. set API keys and base URL
3. install dependencies
4. run `python auto_zone_ai_agent/app.py <your prompt>`
5. open the generated HTML file

## Summary

This project is a compact **AI-powered AutoZone recommendation agent** that:

- accepts a natural-language automotive shopping query
- searches AutoZone products through a SERP API
- fetches detailed product data by SKU
- generates a styled HTML recommendation page

It already demonstrates the main agent-tool-service pattern clearly and is a solid base for expanding into a more complete automotive shopping assistant.
