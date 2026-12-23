author: Geeta Kakrani (Google Developer Expert - AI/ML)
summary: A step-by-step hands-on workshop to claim your $5 Google Cloud credits, build a multi-agent AI application with Google ADK and Gemini on Vertex AI, and deploy it live to Google Cloud Run.
id: build-deploy-agentic-ai-gcp
categories: ai,cloud,python,adk
environments: Web
status: Published
feedback link: https://github.com/geeta-gwalior/agentic-ai-gcp-codelab/issues

# Build & Deploy Agentic AI Applications on Google Cloud

<!-- ------------------------ -->
## Welcome & Workshop Overview
Duration: 5

Welcome to **Build & Deploy Agentic AI Applications on Google Cloud** — a live, hands-on virtual workshop led by **Geeta Kakrani** (Google Developer Expert in AI/ML).

In the next ~2 hours, we will move beyond theory and build a real, production-ready **Agentic AI Application** from scratch and deploy it live on **Google Cloud Run**.

### What You Will Build
You will build **TripGenie (`trip_planner`)** — a **Multi-Agent AI Trip Planner** powered by **Google Agent Development Kit (ADK)** and **Gemini 3.8 Flash on Vertex AI**:

- **Custom Python Tools** — Calculate trip budgets and generate smart packing checklists using Python functions.
- **Live Google Search Agent (`AgentTool`)** — A dedicated specialist sub-agent grounded in real-time Google Search for up-to-date attractions, weather, and local tips.
- **Root Orchestrator Agent** — Automatically decides which tool or sub-agent to call based on what the user asks.
- **Live Cloud Deployment** — Deployed as a serverless web app on **Google Cloud Run** with an interactive chat UI you can share with anyone.

### What You Will Learn
- How to claim and verify your **$5 Google Cloud Workshop Credits** (no credit card required).
- How AI Agents differ from simple chatbots (Reasoning + Tools + Orchestration).
- How to build single-agent and multi-agent systems using **Google ADK (`google-adk`)**.
- How to test and inspect agent tool calls visually using **ADK Web UI (`adk web`)**.
- How to deploy your agent live to **Google Cloud Run** in a single command.

### Prerequisites
- A **personal Google account (Gmail)** (recommended over corporate or university accounts).
- A modern web browser (Chrome recommended).
- Basic Python familiarity — **no prior AI Agent or Google Cloud experience is required!**

Positive
: **Zero Local Setup Needed!** We will build everything inside **Google Cloud Shell Editor** (a browser-based VS Code IDE built into Google Cloud). You do not need to install Python, Docker, or `gcloud` on your laptop.

<!-- ------------------------ -->
## Claim Your $5 Google Cloud Credits
Duration: 10

Google Cloud has approved **$5 in free trial credits** for every participant in this workshop — **no credit card or payment details required**. Follow these exact steps to claim your credits and verify your billing account.

### Step 1: Prepare Your Browser
1. Open a **Google Chrome** window signed into your **personal Gmail account**.
2. Avoid using a work, company, or college/university Google Workspace account, as administrators often block external billing accounts.

Negative
: **Troubleshooting Tip:** If you are signed into multiple Google accounts in the same browser, open an **Incognito Window** (`Ctrl + Shift + N` on Windows / `Cmd + Shift + N` on Mac) before clicking the credit link so the credit attaches to the right Gmail account.

### Step 2: Open the Workshop Credit Claim Link
1. Open the **Google Cloud Credit Claim Link** shared by Geeta in the **Google Meet chat**:
   ```text
   https://trygcp.dev/claim/YOUR-WORKSHOP-CODE
   ```
   *(Instructor Note: Replace `YOUR-WORKSHOP-CODE` with the exact workshop credit URL before publishing, or copy the link shared live in Google Meet chat.)*
2. Sign in with your personal Gmail account if prompted.
3. Review the credit details confirming **$5 in Google Cloud Credits** for this workshop.
4. Click **Accept and Continue** (or **Claim Credits**).

### Step 3: Verify Your Credits in Google Cloud Console
1. After accepting, you will be redirected to the **Google Cloud Console** ([console.cloud.google.com](https://console.cloud.google.com)).
2. Open the left-hand navigation menu (**☰**) → click **Billing**.
3. If prompted to select a billing account, choose **Google Cloud Platform Trial Billing Account** (or the newly created credits billing account).
4. In the left sidebar under Billing, click **Credits**.
5. Confirm that you see your **$5.00 promotional credit** listed as **Active**.

Positive
: **You will NOT be charged!** Once the $5 credit is applied, all Vertex AI API calls and Cloud Run deployments in this workshop will consume only a few cents from your promotional credit.

### Step 4: Create a New Google Cloud Project
1. In the top navigation bar of the Google Cloud Console, click the **Project Selector** dropdown (next to the Google Cloud logo).
2. Click **New Project** (top right of the modal).
3. Enter a project name, for example:
   ```text
   adk-agent-workshop
   ```
4. Under **Billing account**, make sure your **Credits Billing Account** is selected.
5. Click **Create** and wait ~10 seconds.
6. Once created, click **Select Project** from the notification bell (or select it from the top Project Selector dropdown).

Positive
: **Checkpoint!** Make sure your new project name appears in the top bar of the Google Cloud Console before moving to the next step.

<!-- ------------------------ -->
## Understanding AI Agents & Google ADK
Duration: 5

Before writing code, let's build a crystal-clear mental model of what makes an application **Agentic**.

### Chatbot vs. AI Agent

| Feature | Traditional LLM / Chatbot | Agentic AI Application |
| --- | --- | --- |
| **Capability** | Generates text from training data only | Reasons, plans, and **takes actions** |
| **Tools** | None | Calls Python functions, APIs, Search, Databases |
| **Fresh Data** | Frozen at model cutoff | Fetches live web data via Google Search |
| **Architecture** | Single prompt → single response | **Multi-agent delegation** across specialists |

### Our Multi-Agent Architecture

```text
                       ┌──────────────────────────────────┐
      User Prompt ───▶ │   Root Agent: trip_planner     │
                       │     (Gemini 3.8 Flash / ADK)     │
                       └───────────┬──────────────────────┘
                                   │
             ┌─────────────────────┼─────────────────────┐
             ▼                     ▼                     ▼
  ┌────────────────────┐ ┌────────────────────┐ ┌──────────────────────┐
  │  Custom Tool #1    │ │  Custom Tool #2    │ │  Specialist Sub-Agent│
  │ estimate_budget()  │ │ packing_checklist()│ │  web_search_agent    │
  │  (Pure Python)     │ │  (Pure Python)     │ │  (google_search)     │
  └────────────────────┘ └────────────────────┘ └──────────────────────┘
```

### Why Google Agent Development Kit (ADK)?
- **Code-First Python:** Define agents, tools, and multi-agent teams cleanly in Python.
- **Built-in Developer UI (`adk web`):** Visually inspect every prompt, tool call, argument, and response in real time.
- **One-Command Cloud Deployment (`adk deploy cloud_run`):** Go from local prototype to a live HTTPS URL on Google Cloud Run without writing a Dockerfile.

<!-- ------------------------ -->
## Open Cloud Shell Editor & Enable APIs
Duration: 10

Now let's launch **Google Cloud Shell Editor** (VS Code right inside your browser) and prepare our Google Cloud project.

### Step 1: Open Google Cloud Shell Editor
1. In the top-right toolbar of the Google Cloud Console, click the **Activate Cloud Shell** icon (`>_`).
2. Wait ~15 seconds for Cloud Shell to provision. If a popup asks **"Authorize Cloud Shell"**, click **Authorize**.
3. In the top-right toolbar of the Cloud Shell pane, click **Open Editor** (pencil icon) — and optionally click **Open in new window** for a full-screen IDE experience.
4. Once Cloud Shell Editor opens, open the integrated terminal from the top menu: **Terminal → New Terminal** (or press `` Ctrl + ` ``).

Positive
: **Why Cloud Shell Editor?** You get a full VS Code file explorer on the left, a code editor with Python syntax highlighting in the middle, and an integrated terminal at the bottom — all pre-authenticated with your Google Cloud account!

### Step 2: Set Your Project & Environment Variables
Run the following commands in your Cloud Shell terminal to verify your active project and save environment variables:

```bash
# Check your active project ID
gcloud config get-value project
```

If the output is empty or shows the wrong project, set it explicitly (replace `YOUR_PROJECT_ID` with your actual Project ID from the Cloud Console):

```bash
gcloud config set project YOUR_PROJECT_ID
```

Now export the environment variables we will use throughout this workshop:

```bash
export GOOGLE_CLOUD_PROJECT=$(gcloud config get-value project)
export GOOGLE_CLOUD_LOCATION="global"
export CLOUD_RUN_REGION="us-central1"
export GOOGLE_GENAI_USE_VERTEXAI="TRUE"

echo "Project:          $GOOGLE_CLOUD_PROJECT"
echo "Vertex Location:  $GOOGLE_CLOUD_LOCATION"
echo "Cloud Run Region: $CLOUD_RUN_REGION"
```

Verify that `Project:` prints your actual Google Cloud Project ID.

### Step 3: Enable Required Google Cloud APIs
Our agent needs **Vertex AI** (for Gemini 3.8 Flash), **Cloud Run** (to host the live app), **Cloud Build**, and **Artifact Registry** (to package the container automatically).

Enable all four APIs with a single command:

```bash
gcloud services enable \
  aiplatform.googleapis.com \
  run.googleapis.com \
  cloudbuild.googleapis.com \
  artifactregistry.googleapis.com
```

This usually takes **30 to 60 seconds**. Wait until you see `Operation ... finished successfully.`

### Step 4: Create a Workspace Folder & Install Google ADK
In the **Cloud Shell Editor terminal**, create your workspace folder, set up a Python virtual environment, and install **Google ADK (`google-adk`)**:

```bash
mkdir -p ~/adk-workshop && cd ~/adk-workshop
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install google-adk
```

Verify that ADK is installed correctly:

```bash
adk --version
```

Now open your `adk-workshop` folder in the Cloud Shell Editor Explorer:
1. Click **File → Open Folder…** in the top menu (or run `cloudshell workspace ~/adk-workshop` in the terminal).
2. Select **`adk-workshop`** and click **OK**.
3. Re-open the integrated terminal (**Terminal → New Terminal**) and reactivate your virtual environment:
   ```bash
   source .venv/bin/activate
   ```

Positive
: **Checkpoint!** Your Cloud Shell Editor Explorer should now show the `adk-workshop` folder, and `adk --version` should print a version number without errors.

<!-- ------------------------ -->
## Build Your First Agent with Custom Tools
Duration: 15

Instead of creating boilerplate files manually, Google ADK includes a built-in scaffolding command — **`adk create`** — that automatically generates the entire agent package for you:
- `__init__.py` — Exports the agent module.
- `agent.py` — Starter template defining `root_agent`.
- `.env` — Automatically configured with your Vertex AI Project ID and Region.

### Step 1: Scaffold the Agent Using `adk create`
Make sure you are inside `~/adk-workshop` with your `.venv` activated, then run:

```bash
cd ~/adk-workshop
adk create trip_planner
```

Follow the interactive prompts in your terminal:
1. **Choose a model for the root agent:** Select **`gemini-3.8-flash`** (or Option `1` and update the model in `agent.py`).
2. **Choose a backend:** Select **`Vertex AI`** (Option `2` — this uses your $5 Google Cloud credits, no API key needed!).
3. **Enter Google Cloud project ID:** Press **Enter** to accept your active project (or paste your Project ID).
4. **Enter Google Cloud region:** Type **`global`** and press **Enter** *(required for Gemini 3.x models on Vertex AI)*.

### Step 2: Inspect the Auto-Generated Files in Cloud Shell Editor
Look at the **Explorer** sidebar on the left side of **Cloud Shell Editor** — you will see the new **`trip_planner/`** folder automatically created with:
- `trip_planner/__init__.py`
- `trip_planner/agent.py`
- `trip_planner/.env`

Click **`trip_planner/.env`** in the Explorer sidebar to verify it already contains `GOOGLE_GENAI_USE_VERTEXAI=1`, your Project ID, and `GOOGLE_CLOUD_LOCATION=global`!

Positive
: **Quick Test (Optional):** You can already chat with the starter agent right now by running `adk run trip_planner` in the terminal and typing `exit` when done!

### Step 3: Add Custom Python Tools to `trip_planner/agent.py`
Now let's upgrade the generated `trip_planner/agent.py` by giving our agent two real Python tools:
1. `estimate_trip_budget` — Calculates a realistic trip budget breakdown (stay, food, local transport, activities).
2. `get_packing_checklist` — Generates a tailored packing list based on climate and trip style.

Notice how **type hints** and **clear docstrings** tell Gemini *when* and *how* to call each Python function!

1. In the left **Explorer** sidebar of Cloud Shell Editor, click **`trip_planner/agent.py`**.
2. Select all existing code (`Ctrl + A` / `Cmd + A`) and replace it with the following Python code:

```python
from google.adk.agents.llm_agent import Agent


def estimate_trip_budget(
    city: str,
    days: int,
    travel_style: str = "mid-range",
    currency: str = "USD",
) -> dict:
    """Estimates a daily and total trip budget for a destination.

    Args:
        city: Name of the destination city (e.g., "Tokyo", "Bengaluru", "Paris").
        days: Number of days for the trip (must be >= 1).
        travel_style: One of "budget", "mid-range", or "luxury".
        currency: Currency label for display (default: "USD").

    Returns:
        A dictionary containing the itemized daily and total estimated budget.
    """
    days = max(1, days)
    style = travel_style.lower().strip()

    daily_rates_usd = {
        "budget": {"stay": 40, "food": 20, "transport": 10, "activities": 15},
        "mid-range": {"stay": 120, "food": 45, "transport": 25, "activities": 35},
        "luxury": {"stay": 320, "food": 110, "transport": 60, "activities": 90},
    }
    rates = daily_rates_usd.get(style, daily_rates_usd["mid-range"])
    daily_total = sum(rates.values())
    trip_total = daily_total * days

    return {
        "status": "success",
        "city": city,
        "days": days,
        "travel_style": style if style in daily_rates_usd else "mid-range",
        "currency": currency,
        "daily_breakdown_usd": rates,
        "daily_total_usd": daily_total,
        "estimated_total_usd": trip_total,
        "note": "Estimates exclude international flights.",
    }


def get_packing_checklist(climate: str, days: int, trip_type: str = "leisure") -> dict:
    """Generates a smart packing checklist tailored to climate and trip type.

    Args:
        climate: Expected weather, e.g., "warm", "cold", "rainy", or "mild".
        days: Number of days for the trip.
        trip_type: Purpose of the trip, e.g., "leisure", "business", or "adventure".

    Returns:
        A dictionary with categorized packing essentials.
    """
    essentials = [
        "Passport / Government ID",
        "Phone charger & power bank",
        "Universal travel adapter",
        f"{min(days + 1, 7)} sets of outfits",
        "Personal toiletries & medications",
    ]

    climate_items = {
        "warm": ["Sunscreen (SPF 50)", "Sunglasses", "Breathable cotton wear", "Reusable water bottle"],
        "cold": ["Insulated jacket", "Thermal layers", "Gloves & beanie", "Warm socks"],
        "rainy": ["Compact umbrella", "Waterproof rain jacket", "Water-resistant shoes", "Quick-dry pouch"],
        "mild": ["Light jacket or cardigan", "Comfortable walking shoes", "Layering t-shirts"],
    }

    type_items = {
        "business": ["Laptop & charger", "Formal attire", "Business cards / LinkedIn QR"],
        "adventure": ["Hiking shoes", "Daypack", "First-aid mini kit", "Quick-dry towel"],
        "leisure": ["Camera / extra storage", "Casual evening outfit", "Day tote bag"],
    }

    return {
        "status": "success",
        "climate": climate,
        "trip_type": trip_type,
        "essentials": essentials,
        "weather_specific": climate_items.get(climate.lower(), climate_items["mild"]),
        "trip_specific": type_items.get(trip_type.lower(), type_items["leisure"]),
    }


root_agent = Agent(
    name="trip_planner",
    model="gemini-3.8-flash",
    description="A helpful AI trip planner that plans trips, estimates budgets, and prepares packing lists.",
    instruction="""You are TripGenie, a friendly, concise, and practical AI Trip Planner.

Follow these rules:
1. When the user asks about trip costs or budgets, ALWAYS call `estimate_trip_budget`.
2. When the user asks what to pack, ALWAYS call `get_packing_checklist`.
3. Present tool outputs cleanly with bullet points and helpful travel tips.
4. Keep responses structured, practical, and easy to skim.
""",
    tools=[estimate_trip_budget, get_packing_checklist],
)
```

3. Press **`Ctrl + S`** (Windows/Linux) or **`Cmd + S`** (Mac) to save `trip_planner/agent.py`.

Positive
: **How ADK Works Under the Hood:** You did not write any JSON schemas! ADK automatically inspects the Python function signature, type annotations (`str`, `int`), and docstring of `estimate_trip_budget` and `get_packing_checklist` and exposes them to Gemini as structured function tools.

<!-- ------------------------ -->
## Upgrade to Multi-Agent with Live Google Search
Duration: 15

Right now, our agent can run custom Python tools — but what if a user asks:
> *"What are the top trending cafes or events happening in Bengaluru this weekend?"*

LLMs don't know live, real-time events unless we give them **Google Search grounding**!

In Google ADK, the built-in `google_search` tool cannot be mixed directly inside the same agent alongside custom Python functions. Instead, ADK gives us a powerful **Multi-Agent Pattern**: **`AgentTool`**!

We will:
1. Create a specialist **`web_search_agent`** whose only job is live web research using `google_search`.
2. Wrap `web_search_agent` inside `AgentTool(agent=web_search_agent)`.
3. Give that `AgentTool` to our **`root_agent` (`trip_planner`)** alongside our custom Python tools!

### Step 1: Update `trip_planner/agent.py` in Cloud Shell Editor
1. Open **`trip_planner/agent.py`** in Cloud Shell Editor.
2. Select all (`Ctrl + A` / `Cmd + A`) and replace it with the upgraded **Multi-Agent** Python code below:

```python
from google.adk.agents.llm_agent import Agent
from google.adk.tools import google_search
from google.adk.tools.agent_tool import AgentTool


def estimate_trip_budget(
    city: str,
    days: int,
    travel_style: str = "mid-range",
    currency: str = "USD",
) -> dict:
    """Estimates a daily and total trip budget for a destination.

    Args:
        city: Name of the destination city (e.g., "Tokyo", "Bengaluru", "Paris").
        days: Number of days for the trip (must be >= 1).
        travel_style: One of "budget", "mid-range", or "luxury".
        currency: Currency label for display (default: "USD").

    Returns:
        A dictionary containing the itemized daily and total estimated budget.
    """
    days = max(1, days)
    style = travel_style.lower().strip()

    daily_rates_usd = {
        "budget": {"stay": 40, "food": 20, "transport": 10, "activities": 15},
        "mid-range": {"stay": 120, "food": 45, "transport": 25, "activities": 35},
        "luxury": {"stay": 320, "food": 110, "transport": 60, "activities": 90},
    }
    rates = daily_rates_usd.get(style, daily_rates_usd["mid-range"])
    daily_total = sum(rates.values())
    trip_total = daily_total * days

    return {
        "status": "success",
        "city": city,
        "days": days,
        "travel_style": style if style in daily_rates_usd else "mid-range",
        "currency": currency,
        "daily_breakdown_usd": rates,
        "daily_total_usd": daily_total,
        "estimated_total_usd": trip_total,
        "note": "Estimates exclude international flights.",
    }


def get_packing_checklist(climate: str, days: int, trip_type: str = "leisure") -> dict:
    """Generates a smart packing checklist tailored to climate and trip type.

    Args:
        climate: Expected weather, e.g., "warm", "cold", "rainy", or "mild".
        days: Number of days for the trip.
        trip_type: Purpose of the trip, e.g., "leisure", "business", or "adventure".

    Returns:
        A dictionary with categorized packing essentials.
    """
    essentials = [
        "Passport / Government ID",
        "Phone charger & power bank",
        "Universal travel adapter",
        f"{min(days + 1, 7)} sets of outfits",
        "Personal toiletries & medications",
    ]

    climate_items = {
        "warm": ["Sunscreen (SPF 50)", "Sunglasses", "Breathable cotton wear", "Reusable water bottle"],
        "cold": ["Insulated jacket", "Thermal layers", "Gloves & beanie", "Warm socks"],
        "rainy": ["Compact umbrella", "Waterproof rain jacket", "Water-resistant shoes", "Quick-dry pouch"],
        "mild": ["Light jacket or cardigan", "Comfortable walking shoes", "Layering t-shirts"],
    }

    type_items = {
        "business": ["Laptop & charger", "Formal attire", "Business cards / LinkedIn QR"],
        "adventure": ["Hiking shoes", "Daypack", "First-aid mini kit", "Quick-dry towel"],
        "leisure": ["Camera / extra storage", "Casual evening outfit", "Day tote bag"],
    }

    return {
        "status": "success",
        "climate": climate,
        "trip_type": trip_type,
        "essentials": essentials,
        "weather_specific": climate_items.get(climate.lower(), climate_items["mild"]),
        "trip_specific": type_items.get(trip_type.lower(), type_items["leisure"]),
    }


# Specialist Sub-Agent: Dedicated to live web research using Google Search
web_search_agent = Agent(
    name="web_search_agent",
    model="gemini-3.8-flash",
    description="Searches the live web for real-time city weather, top attractions, restaurants, and local events.",
    instruction="""You are a live travel research specialist.
Use the `google_search` tool to find accurate, up-to-date information about destinations,
current weather, top attractions, local food spots, and travel advisories.
Return concise, factual bullet points.""",
    tools=[google_search],
)

# Root Orchestrator Agent: Combines custom Python tools + the Search Specialist Agent
root_agent = Agent(
    name="trip_planner",
    model="gemini-3.8-flash",
    description="A multi-agent AI trip planner with live web search, budget estimation, and packing assistance.",
    instruction="""You are TripGenie, an expert, friendly AI Trip Planner.

You have three powerful capabilities:
1. `web_search_agent`: Use this to look up real-time weather, top attractions, food spots, or current events in any city.
2. `estimate_trip_budget`: Use this whenever the user asks for trip costs or a budget estimate.
3. `get_packing_checklist`: Use this whenever the user asks what to pack.

When a user asks to plan a complete trip:
- Call `web_search_agent` to check current weather & top things to do.
- Call `estimate_trip_budget` for a realistic cost breakdown.
- Call `get_packing_checklist` based on the climate.
- Synthesize everything into a clean, inspiring, well-structured travel plan!
""",
    tools=[
        AgentTool(agent=web_search_agent),
        estimate_trip_budget,
        get_packing_checklist,
    ],
)
```

3. Press **`Ctrl + S`** (`Cmd + S` on Mac) to save the file.

### Step 2: Add `requirements.txt` for Cloud Deployment
Cloud Run uses `requirements.txt` to know which Python packages to install inside the container:

1. In the Cloud Shell Editor **Explorer** sidebar, right-click the **`trip_planner`** folder and click **New File**.
2. Name the file **`requirements.txt`**.
3. Paste the following line and save (`Ctrl + S` / `Cmd + S`):

```text
google-adk>=1.0.0
```

Positive
: **Why `AgentTool` is a Game-Changer:** By wrapping `web_search_agent` as a tool, our root agent can combine live Google Search grounding AND custom Python business logic in a single user turn!

<!-- ------------------------ -->
## Test & Inspect Locally with ADK Web UI
Duration: 15

Before deploying to the cloud, let's test our multi-agent app interactively inside Cloud Shell using ADK's built-in visual debugger: **`adk web`**.

### Step 1: Launch the ADK Web Server
Make sure you are in the **parent directory** (`~/adk-workshop`, NOT inside `trip_planner/`):

```bash
cd ~/adk-workshop
source .venv/bin/activate
adk web --port 8080 --allow_origins="regex:https://.*\.cloudshell\.dev"
```

*(Why `--allow_origins`? Cloud Shell Web Preview proxies your app through a `*.cloudshell.dev` URL. Without this flag, newer versions of ADK block the UI JavaScript files with `403 Forbidden`.)*

You should see output like:
```text
INFO:     Uvicorn running on http://127.0.0.1:8080 (Press CTRL+C to quit)
```

### Step 2: Open Web Preview in Cloud Shell Editor
1. Look at the top-right toolbar of **Cloud Shell Editor**.
2. Click the **Web Preview** icon (a square with an eye / arrow icon).
3. Click **Preview on port 8080**.
4. A new browser tab will open showing the **ADK Dev UI**!

### Step 3: Chat with Your Multi-Agent App
1. In the top-left dropdown of the ADK Dev UI, select **`trip_planner`**.
2. Try these three prompts one by one and watch the magic happen:

**Prompt 1 — Custom Python Tool:**
```text
Estimate a 4-day mid-range trip budget for Kyoto.
```

**Prompt 2 — Live Google Search Specialist Agent:**
```text
What are 3 must-visit places in Kyoto right now and what is the weather usually like?
```

**Prompt 3 — Full Multi-Agent Orchestration (All 3 Tools Together!):**
```text
Plan a 3-day budget leisure trip to Goa for me. Check top attractions, estimate my budget, and give me a packing checklist for warm weather.
```

### Step 4: Inspect the Agent Trace
Click on the **Events** or **Trace** tab in the left panel of the ADK Dev UI:
- See the exact moment Gemini decided to invoke `web_search_agent`, `estimate_trip_budget`, and `get_packing_checklist`.
- Inspect the JSON arguments passed to each tool and the raw responses returned!

### Step 5: Stop the Local Server
Once you've verified everything works, return to your Cloud Shell terminal and press **`Ctrl + C`** to stop `adk web`.

Negative
: **Common Error Fixes:**
- **Empty dropdown in ADK UI:** Make sure you ran `adk web` from `~/adk-workshop` (the parent folder containing `trip_planner/`), NOT from inside `trip_planner/`.
- **`404 NOT_FOUND` on `Publisher model ...`:** Make sure `trip_planner/agent.py` uses **`gemini-3.8-flash`** AND `trip_planner/.env` has **`GOOGLE_CLOUD_LOCATION=global`** (and in terminal run `export GOOGLE_CLOUD_LOCATION="global"` before restarting `adk web`). Legacy `gemini-2.5-flash` is deprecated for new projects.

<!-- ------------------------ -->
## Deploy Live to Google Cloud Run
Duration: 20

Now for the most exciting part — let's deploy our multi-agent application to **Google Cloud Run** so it runs 24/7 on a public HTTPS URL with serverless autoscaling!

### Step 1: Confirm Your Environment Variables
Run this quick check in Cloud Shell:

```bash
cd ~/adk-workshop
source .venv/bin/activate

export GOOGLE_CLOUD_PROJECT=$(gcloud config get-value project)
export CLOUD_RUN_REGION="us-central1"
export SERVICE_NAME="trip-planner-agent"
export APP_NAME="trip_planner"

echo "Deploying $APP_NAME to project $GOOGLE_CLOUD_PROJECT in $CLOUD_RUN_REGION..."
```

### Step 2: Deploy with One Command (`adk deploy cloud_run`)
Run the following command:

```bash
adk deploy cloud_run \
  --project=$GOOGLE_CLOUD_PROJECT \
  --region=$CLOUD_RUN_REGION \
  --service_name=$SERVICE_NAME \
  --app_name=$APP_NAME \
  --with_ui \
  --allow_origins="regex:https://.*\.run\.app" \
  ./trip_planner
```

### Step 3: Allow Public Access When Prompted
During deployment (which takes ~2–3 minutes), Cloud Run will build a container image automatically using Cloud Build and may ask:
```text
Allow unauthenticated invocations to [trip-planner-agent] (y/N)?
```
Type **`y`** and press **Enter** so you can open your live Agent UI directly in your browser!

### Step 4: Set Vertex AI Location to `global` on Cloud Run
Cloud Run services always run in a specific region (`us-central1`), while **Gemini 3.8 Flash** on Vertex AI uses the **`global`** endpoint. Run this quick 5-second command so your deployed Cloud Run service calls Vertex AI at `global`:

```bash
gcloud run services update $SERVICE_NAME \
  --region=$CLOUD_RUN_REGION \
  --update-env-vars="GOOGLE_GENAI_USE_VERTEXAI=TRUE,GOOGLE_CLOUD_PROJECT=$GOOGLE_CLOUD_PROJECT,GOOGLE_CLOUD_LOCATION=global"
```

Positive
: **What just happened behind the scenes?** `adk deploy cloud_run --with_ui` automatically generated a production Dockerfile, built the container in Cloud Build, pushed it to Artifact Registry, and deployed your serverless agent to `us-central1` — and `gcloud run services update` pointed its Vertex AI calls to the `global` endpoint!

### Step 5: Test Your Live Production Agent!
When the command completes, you will see a live URL like:
```text
Service URL: https://trip-planner-agent-xxxxxxxxxx-uc.a.run.app
```

1. **Click the Service URL** to open your live deployed AI Agent in a new browser tab.
2. Select **`trip_planner`** in the top-left dropdown.
3. Ask it to plan your dream weekend getaway!
4. **Share your live URL** in the Google Meet chat so everyone can see what you built!

### Step 6: Verify in Google Cloud Console (Optional)
1. In the Google Cloud Console, search for **Cloud Run** in the top search bar.
2. Click **`trip-planner-agent`**.
3. Explore the **Metrics**, **Logs**, and **Revisions** tabs — you now have a real, observable, serverless AI agent running in production on Google Cloud.

<!-- ------------------------ -->
## Clean Up & Protect Your Credits
Duration: 5

Cloud Run automatically **scales to zero** when nobody is calling your URL, so an idle service costs practically nothing. However, good cloud engineering means cleaning up workshop resources when you're done experimenting!

### Delete the Cloud Run Service (When You're Done)
When you no longer need the live URL, run:

```bash
gcloud run services delete trip-planner-agent \
  --region=$CLOUD_RUN_REGION \
  --quiet
```

### Check Your Remaining $5 Credits
1. Open the Google Cloud Console → **Billing** → **Credits**.
2. Notice how little of your $5 credit was used — you can keep building and experimenting with the remaining balance!

Negative
: **Remember:** Only run the `delete` command *after* you've finished testing, taking screenshots, or sharing your live demo!

<!-- ------------------------ -->
## Congratulations & Next Steps
Duration: 5

**Congratulations!** You just claimed your Google Cloud credits, built a real **Multi-Agent AI Application** with custom Python tools + live Google Search using **Google ADK & Gemini 3.8 Flash**, tested it visually, and deployed it live to **Google Cloud Run**.

### Ideas to Extend Your Project
Take your `trip_planner` project even further and add it to your GitHub portfolio:
- **Add a Real Weather / Flights API:** Replace mock estimates with live currency conversion or Open-Meteo weather API calls inside your Python tool.
- **Connect an MCP Server:** Plug in Model Context Protocol (MCP) tools (e.g., Google Maps, Notion, or BigQuery) directly into your ADK agent.
- **Add Persistent Memory:** Store user travel preferences in **Cloud Firestore** so your agent remembers past trips.
- **Build a Custom Frontend:** Call your Cloud Run agent's REST API from a React, Next.js, or Streamlit frontend.

### Stay Connected & Keep Learning
Want to go deeper into **Google ADK**, **Agentic AI**, and **Google Cloud**?

- **YouTube (Google ADK Complete Course):** [youtube.com/@geetakakrani](https://www.youtube.com/@geetakakrani)
- **LinkedIn:** [linkedin.com/in/geetakakrani](https://www.linkedin.com/in/geetakakrani)
- **GitHub:** [github.com/geeta-gwalior](https://github.com/geeta-gwalior)
- **Official Google ADK Docs:** [google.github.io/adk-docs](https://google.github.io/adk-docs)

Positive
: **Share Your Win!** Post a screenshot of your deployed Cloud Run Agent UI on LinkedIn, tag **Geeta Kakrani**, and use `#GoogleCloud #GoogleADK #AgenticAI #Gemini`.
