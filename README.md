# Build & Deploy Agentic AI Applications on Google Cloud

Official hands-on Google Codelab (`claat`) repository for the live virtual workshop led by **Geeta Kakrani** (Google Developer Expert — AI/ML).

- **Event Page:** [luma.com/yqdyuj4j](https://luma.com/yqdyuj4j)
- **Interactive Codelab (GitHub Pages):** `https://geeta-gwalior.github.io/agentic-ai-gcp-codelab/`
- **Codelab Source:** [`codelab.md`](./codelab.md)
- **Complete Reference Code:** [`starter-code/city_concierge/`](./starter-code/city_concierge/)

---

## What You Will Build

**TripGenie (`city_concierge`)** — a multi-agent AI travel & city concierge built with **Google Agent Development Kit (ADK)** and **Gemini 2.5 Flash on Vertex AI**, deployed live to **Google Cloud Run** with an interactive web UI.

1. Claim **$5 Google Cloud Workshop Credits** (no credit card required).
2. Configure **Google Cloud Shell** and enable Vertex AI + Cloud Run APIs.
3. Build a single agent with **custom Python tools** (`estimate_trip_budget`, `get_packing_checklist`).
4. Upgrade to a **Multi-Agent Architecture** using `AgentTool` + live **Google Search grounding**.
5. Inspect tool calls & traces locally with **`adk web`**.
6. Deploy live to **Google Cloud Run** with **`adk deploy cloud_run --with_ui`**.

---

## Publishing & Updating the Codelab (Instructor Guide)

### 1. Update the $5 Credit Claim Link (Optional)
Open `codelab.md` and replace `https://trygcp.dev/claim/YOUR-WORKSHOP-CODE` with the exact workshop credit URL.

### 2. Rebuild the Google Codelabs HTML with `claat`
```bash
claat export -o docs codelab.md
```

### 3. Preview Locally Before Pushing
```bash
cd docs/build-deploy-agentic-ai-gcp
python3 -m http.server 8000
# Open http://localhost:8000 in your browser
```

### 4. Publish to GitHub Pages
```bash
git init
git add .
git commit -m "Add Build & Deploy Agentic AI on Google Cloud codelab"
git branch -M main
git remote add origin https://github.com/geeta-gwalior/agentic-ai-gcp-codelab.git
git push -u origin main
```

Then in your GitHub repository:
1. Go to **Settings → Pages**.
2. Under **Build and deployment → Source**, select **Deploy from a branch**.
3. Select branch **`main`** and folder **`/docs`**, then click **Save**.
4. In ~1 minute, your interactive Google Codelab will be live at `https://geeta-gwalior.github.io/agentic-ai-gcp-codelab/`!

---

## Connect with Geeta Kakrani
- **YouTube:** [youtube.com/@geetakakrani](https://www.youtube.com/@geetakakrani)
- **LinkedIn:** [linkedin.com/in/geetakakrani](https://www.linkedin.com/in/geetakakrani)
- **GitHub:** [github.com/geeta-gwalior](https://github.com/geeta-gwalior)
