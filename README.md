<div align="center">
  <img src="assets/brand/food-for-thought-banner.jpg" alt="Swiggy Food for Thought 2.0 — Crack the case. Shape the taste." width="100%" />

  <br />

  <h1>🍊 SwiggySquad</h1>
  <p><strong>One squad. One shared cart. One delicious order.</strong></p>
  <p>A mobile-first group ordering prototype for the Swiggy Food for Thought 2.0 challenge.</p>

  <p>
    <img src="https://img.shields.io/badge/React-19-149eca?logo=react&logoColor=white" alt="React 19" />
    <img src="https://img.shields.io/badge/Vite-6-646cff?logo=vite&logoColor=white" alt="Vite 6" />
    <img src="https://img.shields.io/badge/Express-4-282c3f?logo=express&logoColor=white" alt="Express 4" />
    <img src="https://img.shields.io/badge/Swiggy%20Food-MCP-ff5200" alt="Swiggy Food MCP" />
    <img src="https://img.shields.io/badge/DRY_RUN-on-2e8b57" alt="Dry run on by default" />
  </p>
</div>

## The idea

College friends usually know what they want individually, but ordering together turns into a long chat about food, budget, and who owes whom. SwiggySquad gives the group one place to decide: each friend adds their own food, sees their own budget, and pays a simulated share of one shared bill.

<p align="center">
  <img src="docs/squad-flow.gif" alt="Animated SwiggySquad flow: create a squad, pick food, split the bill, and enjoy one order" width="100%" />
</p>

### What you can do

| Screen | What happens |
| --- | --- |
| **Squad** | Connect Swiggy, choose a saved address or use your current location, set a per-person budget, create a squad, and copy an invite link. |
| **Shared cart** | Search restaurants, browse a menu, add personal picks, see live budget bars, and request an AI pick. |
| **Split & pay** | Build the Swiggy cart, split shared fees among people who ordered, simulate each person's payment, and see the order gate. |
| **MCP activity** | Inspect tool names, sanitized arguments, and responses in the demo UI. Tokens and authorization headers are removed. |

**New to SwiggySquad?** Download the [illustrated user manual (PDF)](assets/SwiggySquad-User-Manual.pdf) or the [presentation quick guide (PPTX)](assets/SwiggySquad-Quick-Guide.pptx). The deployed portal’s **How to use** link opens the same PDF, and its footer offers both downloads. The editable [Markdown guide](docs/user-guide.md) is also available.

<p align="center">
  <img src="SS/01-start-a-squad.png" alt="SwiggySquad start screen preview" width="22%" />
  <img src="SS/02-squad-and-invite.png" alt="SwiggySquad invite screen preview" width="22%" />
  <img src="SS/03-shared-cart.png" alt="SwiggySquad shared cart screen preview" width="22%" />
  <img src="SS/04-split-and-pay.png" alt="SwiggySquad split and pay screen preview" width="22%" />
</p>

The `SS/` folder contains the screen preview images used in both downloadable guides.

### Safety defaults

- `DRY_RUN=true` is the default. The demo never places an order.
- “Pay my share” is a UI simulation and does not process money.
- Mock mode uses sample addresses, restaurants, menu items, and fees.
- Swiggy Food's documented ₹1,000 order cap is enforced before cart confirmation.
- Order placement is never retried automatically.

## Architecture

```mermaid
flowchart LR
  A[Friends in browser tabs] -->|React + Vite| B[Express backend]
  A <-->|Poll every 2 seconds| B
  B -->|Squad, members, budgets, simulated payments| C[(In-memory locally; Upstash Redis on Vercel)]
  B -->|Official MCP SDK · OAuth 2.1 + PKCE| D[Swiggy Food MCP]
  D --> E[Addresses · restaurants · menus · cart · tracking]
  B -->|Sanitized request and response log| A
```

The squad layer stays in the backend; Swiggy Food MCP provides real food commerce data and actions. The browser never receives the Swiggy access or refresh token.

## Run locally

### Requirements

- Node.js 20 or later
- npm

### Start the mock demo

```bash
npm install
cp .env.example .env
npm run dev
```

On Windows PowerShell, use `Copy-Item .env.example .env` instead of `cp` if needed. Open **http://localhost:5173**. Vite serves the frontend and proxies `/api` to the Express backend at port 3001.

The included `.env.example` starts with:

```dotenv
MOCK_MODE=true
DRY_RUN=true
```

No account or API key is needed for the mock flow. The mock fees are sample amounts; live billing comes from Swiggy's cart response.

## Two-minute demo recording

1. Create a squad as **Aanya**, keep the ₹350 budget, select the sample address, and press **Create a squad**.
2. Copy the invite link. Open it in a private window or a second browser profile and join as **Rohan**.
3. Search for **Biryani**, select **Biryani By Kilo**, and add a different menu item in each browser.
4. Show the per-person budget bar and each person's picks updating in the other tab.
5. Press **AI pick** to show an affordable suggestion, then add it if you like.
6. Press **Build Swiggy cart** and open **Split & pay**. Show the shared fees, individual shares, and delivery threshold.
7. Press **Pay my share** in both browser windows. Show the payment status syncing across tabs and the order button remaining demo-locked.
8. Expand **Swiggy MCP activity** to show the sanitized address, search, menu, and cart exchanges.

## Connect a real Swiggy account

Swiggy's Food server uses Streamable HTTP and OAuth 2.1 with PKCE. The app keeps OAuth tokens in the backend process and uses the official `@modelcontextprotocol/sdk` client.

1. Set `MOCK_MODE=false` in `.env` and restart the app.
2. Press **Connect Swiggy** and finish the Swiggy authorization flow.
3. After authorization, the backend calls `tools/list`, prints every tool name and input schema to its console, and records the sanitized result in **Swiggy MCP activity**.
4. Choose a saved address or use the current-location button. For a live account, Swiggy must be connected before saving a new location. The app uses tools discovered from the authenticated Food server and checks that each requested tool exists.

The documented food journey is `get_addresses` → `search_restaurants` → `get_restaurant_menu` → `update_food_cart` → `get_food_cart` → `place_food_order` → `track_food_order`. With `DRY_RUN=true`, SwiggySquad stops before `place_food_order`.

To inspect the live tool catalogue independently when you already have a server-side OAuth access token, run:

```powershell
$env:SWIGGY_ACCESS_TOKEN = "<access-token>"
npm run mcp:list
```

The CLI output contains every tool name and its input schema. Never paste a real token into a public terminal recording or commit it to Git.

## Deploy frontend and backend together on Vercel

Vercel builds the React frontend with Vite and publishes the static site from `dist/`. The Express app is exposed separately as the serverless API function in `api/index.ts`, and the `/api/*` rewrite sends API requests to it. The frontend stays at `/`; the backend handles API routes such as `/api/addresses` and `/api/auth/callback`. In **Build & Output Settings**, use the Vite framework preset, keep the Root Directory at `./`, and set **Output Directory** to `dist`.

### 1. Push the project to GitHub

The target repository shared for this project is:

**https://github.com/HRVargiya-2000s/FFT-2.0-by-Swiggy**

From the project folder, connect the initialized repository to the supplied remote, then commit and push:

```bash
git remote add origin https://github.com/HRVargiya-2000s/FFT-2.0-by-Swiggy.git
git add .
git commit -m "Build SwiggySquad prototype"
git push -u origin main
```

If `origin` is already configured, keep it and verify it points to the URL above. If this folder is not a Git repository, initialize it first with `git init -b main`. If GitHub already has commits, fetch and integrate its history first. Do not force-push over existing work.

### 2. Import the repository into Vercel

In Vercel, choose **Add New → Project**, import `HRVargiya-2000s/FFT-2.0-by-Swiggy`, and deploy. The checked-in `vercel.json` selects Vite, runs `npm run build`, publishes `dist/`, and routes `/api/*` to the Express function in `api/index.ts`.

### 3. Set environment variables in Vercel

Add these in **Project → Settings → Environment Variables**, then redeploy:

| Name | Demo value | Notes |
| --- | --- | --- |
| `MOCK_MODE` | `true` | Start with sample food data. Set to `false` only after the OAuth callback is registered and live MCP access is ready. |
| `DRY_RUN` | `true` | Keep on for a safe demo. |
| `APP_URL` | *(optional)* | Vercel invite links and OAuth callbacks use the incoming deployed HTTPS host automatically. Set this only for a non-Vercel local/custom setup. |
| `OAUTH_REDIRECT_URI` | *(leave unset on Vercel)* | Production OAuth registers the current deployment host at `/api/auth/callback`. For local development it defaults to `http://localhost:3001/api/auth/callback`. Remove any Vercel value that points to `localhost`. |
| Upstash REST URL | Required for Vercel squads | The app accepts `STORAGE_KV_REST_API_URL`, `UPSTASH_REDIS_REST_URL`, or `KV_REST_API_URL`. |
| Upstash write token | Required for Vercel squads | The app accepts `STORAGE_KV_REST_API_TOKEN`, `UPSTASH_REDIS_REST_TOKEN`, or `KV_REST_API_TOKEN`. Keep it as a Vercel secret; do not use the read-only token. |
| `ANTHROPIC_API_KEY` | *(optional)* | Enables Claude menu suggestions. Leave unset to use the built-in budget-based fallback. |

Keep secret values in Vercel's server environment settings. Do not prefix secrets with `VITE_`; Vite exposes `VITE_` variables to browser code.

Squad data must be shared between Vercel function instances for invite links to work across devices. Attach an Upstash Redis database to the Vercel project, add the two variables above, and redeploy. Without shared storage, deployed squad creation returns an actionable setup error instead of creating an invite that friends cannot open. Local development continues to use in-memory state.

### 4. Verify the deployment

- Open the Vercel URL and create a mock squad.
- Open its invite link in another browser profile and join.
- Add food in both tabs and check that the demo state updates.
- Confirm the **Demo mode** banner is visible and order placement remains disabled.

### Prototype state limitation

On Vercel, squads and their cart state are stored in Upstash Redis when the shared-storage variables above are configured; without them, deployed squad creation is blocked with a setup message. Local development keeps using in-memory state. Activity logs, OAuth tokens, and pending OAuth state remain in process memory in this prototype.

## Configuration

| Variable | Default | Purpose |
| --- | --- | --- |
| `PORT` | `3001` | Local Express port |
| `APP_URL` | `http://localhost:5173` | Frontend and invite-link origin |
| `OAUTH_REDIRECT_URI` | `http://localhost:3001/api/auth/callback` | Local override. Leave it unset in Vercel; production derives the HTTPS callback from the request host. |
| `MOCK_MODE` | `true` | Use fixture data instead of live Food MCP |
| `DRY_RUN` | `true` | Prevent the real order-placement tool |
| `ANTHROPIC_API_KEY` | empty | Optional AI item suggestions |

## Project layout

```text
docs/             # Animated product-flow illustration and editable user guide
SS/               # Screen previews used in the PDF and presentation
assets/           # Downloadable PDF manual, PPTX guide, and brand assets
assets/brand/     # Challenge and Swiggy assets supplied for this project
scripts/generate-guides.py # Rebuild the PDF, PPTX, and SS previews
server/index.ts   # Express API, OAuth, MCP client, and in-memory squad state
src/main.tsx      # React screens and polling client
src/style.css     # Mobile-first Swiggy-inspired UI and motion
api/index.ts      # Vercel serverless function entrypoint for the Express API
vercel.json       # One-project Vercel deployment settings
```

## Official references

- [Swiggy Builders Club start guide](https://mcp.swiggy.com/builders/docs/)
- [Authenticate with OAuth 2.1 + PKCE](https://mcp.swiggy.com/builders/docs/start/authenticate/)
- [Build an agent](https://mcp.swiggy.com/builders/docs/start/developer/build-an-agent/)
- [Connect with an MCP SDK](https://mcp.swiggy.com/builders/docs/build/connect-with-mcp-sdk/)
- [MCP protocol](https://mcp.swiggy.com/builders/docs/reference/protocol/)
- [Food tools reference](https://mcp.swiggy.com/builders/docs/reference/food/)
- [Food ordering recipe](https://mcp.swiggy.com/builders/docs/build/recipes/order-food/)
- [Vercel Express](https://vercel.com/docs/frameworks/backend/express)
- [Vercel Vite](https://vercel.com/docs/frameworks/frontend/vite)

<div align="center">
  <sub>Built for Swiggy Food for Thought 2.0 · Shared meals, fewer “who ordered this?” messages.</sub>
</div>
