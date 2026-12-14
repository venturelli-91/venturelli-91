<div align="center">

<img width="100%" src="assets/hero.svg" alt="Aurélio Venturelli, Full Stack Engineer and AI Workflows. React, TypeScript, Node.js, Python" />

**Open to remote full stack and product roles · Available across time zones**

</div>

<h3 align="center"><img width="100%" src="assets/section-about.svg" alt="About" /></h3>

<table>
<tr>
<td width="140" align="center">

<img src="https://github.com/venturelli-91.png" width="110" alt="Portrait of Aurélio Venturelli" />

**Brasília, Brazil**<br/>
UTC-3 · Remote<br/>
English · Portuguese

</td>
<td>

Full Stack Engineer with **4+ years shipping products from idea to production** with React, TypeScript, Node.js and Python, after **14 years as a Chemistry teacher**.

Now at **Engineering Brasil**, where I cut a telecom's delay in detecting network incidents from **up to 7 days to under 24 hours** with a daily Python and BigQuery pipeline: **~4M rows a day, 0 malformed rows**.

I have put **three AI workflows into production**, working directly with client teams: an HR usage report, a CRM lead pipeline and a RAG support assistant for 13,000+ students.

</td>
</tr>
</table>

<h3 align="center"><img width="100%" src="assets/section-triumphs.svg" alt="Triumphs" /></h3>

<img width="100%" src="assets/triumphs.svg" alt="Network-incident detection cut from 7 days to under 24 hours at Engineering Brasil. About 4M rows a day with 0 malformed rows at Engineering Brasil. RAG assistant for 13,000+ students at Mibbers. Mobile blocking time from 10,270 ms to 0 ms at Refatorando. 16 days to production with 503 tests at Slyng. 50+ developers mentored, 10+ got job offers, at Refatorando." />

<h3 align="center"><img width="100%" src="assets/section-career.svg" alt="Career" /></h3>

<details open>
<summary><b>Engineering Brasil</b> · Software Engineer · <i>Oct 2026 – Present</i></summary>

<br/>

> Data pipelines for a major Brazilian telecom

- Moved the network inventory from a weekly file to a daily pipeline, with no change to the portal.
- Built a validation chain that stops a bad file from replacing the last good one: ~4M rows in under 5 minutes, 146 tests.
- Chose tools by measurement: plain Python ran the conversion **10x faster than Vaex**, and a 3.9M-customer reconciliation ran **4x faster than PySpark**.

`Python` `BigQuery` `Google Cloud` `Oracle` `Control-M` `Airflow` `PySpark`

</details>

<details>
<summary><b>Slyng</b> · Software Engineer · <i>Sep 2026 – Oct 2026</i></summary>

<br/>

> AI-adoption startup that has trained 250+ professionals at Tok & Stok, Mobly and CPFL

- Shipped a training-usage report to production in **16 days**, live at the first 2 client companies.
- Made the report fail closed: one wrong number or the wrong company stops the output. **503 tests**.
- Cut the payload by **64%** to lower the LLM token cost of each report.

`TypeScript` `Next.js` `Supabase` `Clerk` `Claude Code` `MCP` `Vitest`

</details>

<details>
<summary><b>Mibbers</b> · Full Stack Engineer · <i>Oct 2025 – Sep 2026</i></summary>

<br/>

> Digital learning platform with 13,000+ active students

- Designed the community product end to end, adopted by the first producer and its 500 active customers.
- Made a passwordless PIN the main sign-in across 3 products: **97% of the first 100 members-area users** verified successfully.
- Built a RAG support assistant with pgvector and DeepSeek, chosen through evals on cost, latency and accuracy.

`Next.js` `TypeScript` `NestJS` `OpenAPI` `n8n` `pgvector` `DeepSeek API`

</details>

<details>
<summary><b>Refatorando</b> · Product Engineer · <i>Aug 2025 – Sep 2026</i></summary>

<br/>

> Tech-education company with 150,000+ active users and R$30M+ in revenue

- Automated a manual sales task for 200+ leads: an LLM judge writes to the CRM only at ≥0.8 confidence.
- Created the MVB Incubator, where ~70 junior developers work on a real product.
- Rebuilt the AI program's landing page: mobile blocking time from **10,270 ms to 0 ms**, PageSpeed **98 mobile and 100 desktop**.
- Mentored **50+ developers**; 10+ got job offers.

`Next.js` `Express.js` `n8n` `DeepSeek API` `Python` `Node.js`

</details>

<details>
<summary><b>Freelance · JOBmodel</b> · Full Stack Engineer · <i>Oct 2022 – Apr 2026</i></summary>

<br/>

> São Paulo startup building a creator and advertiser platform

- Built the frontend of a 3-role platform as one of 3 developers, with 7 route groups and 15 domain services.
- Put all data access behind **29 custom hooks** and closed an SSR exposure on admin routes.
- Replaced Google Maps with IBGE and OpenStreetMap data, removing per-request billing.

`Next.js 14` `TypeScript` `Socket.io`

</details>

<h3 align="center"><img width="100%" src="assets/section-arsenal.svg" alt="Arsenal" /></h3>

<div align="center">

<img src="https://skillicons.dev/icons?i=ts,react,nextjs,tailwind,nodejs,nestjs,express,python,go,java,postgres,supabase,prisma,gcp,azure,docker,cloudflare,vercel,githubactions,git&perline=10" alt="TypeScript, React, Next.js, Tailwind, Node.js, NestJS, Express, Python, Go, Java, PostgreSQL, Supabase, Prisma, Google Cloud, Azure, Docker, Cloudflare, Vercel, GitHub Actions, Git" />

<br/>

| Field | Tools |
| :-- | :-- |
| **Frontend** | React · Next.js · TypeScript · TanStack Query · Zustand · Zod · Tailwind CSS · Radix UI · Socket.io · ARIA |
| **Backend & APIs** | Node.js · NestJS · Express.js · Python · Go · Java · REST · OpenAPI · Prisma · PostgreSQL · Supabase |
| **Data & Cloud** | BigQuery · PySpark · Oracle · Control-M · Airflow · Google Cloud · Azure · Docker · Cloudflare R2 |
| **AI** | Claude Code · MCP · LangGraph · RAG · pgvector · AI agents · LLM-as-judge · evals · n8n · LLM gateways |
| **Quality & Delivery** | pytest · Vitest · Go testing · k6 · code review · GitHub Actions · CI/CD · Biome |

</div>

<h3 align="center"><img width="100%" src="assets/section-masterworks.svg" alt="Masterworks" /></h3>

<a href="https://github.com/venturelli-91/agent-softhouse-orchestrator"><img width="100%" src="assets/project-orchestrator.svg" alt="Agent Orchestrator: from a plain-English request to a draft PR. TypeScript and LangGraph.js" /></a>

Triage, planning, dev, review and QA agents turn a request into a draft PR, and a person approves the exact commit before anything merges. The rules live in code, not prompts: token budget, 3-revision cap and **81 unit tests**.

<a href="https://github.com/venturelli-91/comporta_proxy"><img width="100%" src="assets/project-comporta.svg" alt="Comporta: LLM gateway with keys, budgets and data masking. Go and k6" /></a>

A key per app, rate limits, monthly budgets and masking of Brazilian personal data (**0.97 precision, 0.91 recall**). Load-tested with k6 against a simulated provider: **~1,000 req/s with ~1.7 ms p95 overhead**.

<details>
<summary><b>More projects</b></summary>

<br/>

| Project | Description | Stack |
| :-- | :-- | :-- |
| [**API Mock Studio**](https://github.com/venturelli-91/APImock_studio) | Postman-inspired API testing with real HTTP requests and persisted history | Next.js · TypeScript · Tailwind |
| [**Hotel Reservation**](https://github.com/venturelli-91/smart_hospitality_booking_platform) | E-commerce platform for hotel reservations with integrated database | React · Node.js · PostgreSQL |
| [**Posts CRUD**](https://github.com/venturelli-91/posts_crud) | Full CRUD with optimistic updates and client-side caching | React Query · Zustand · Radix |
| [**Timeline Board**](https://github.com/venturelli-91/timeline_board) | Task management with timeline and drag-and-drop | Next.js · TypeScript · Zustand |
| [**Sales Dashboard**](https://github.com/venturelli-91/smart_sales_dashboard) | Sales dashboard with full backend integration | React · Node.js · PostgreSQL |

</details>

<h3 align="center"><img width="100%" src="assets/section-honours.svg" alt="Honours" /></h3>

<div align="center">

| Honour | Institution | Date |
| :-- | :-- | :-- |
| **Claude Code in Action** (certification) | Anthropic | Mar&nbsp;2026 |
| **Spec-driven development and context engineering** (workshop) | Tech Leads Club | May&nbsp;2026 |
| **Systems Analysis and Development** (technologist degree) | Estácio de Sá | 2021&#8288;–&#8288;2024 |
| **Chemistry Education** (bachelor's degree) | University of Brasília (UnB) | 2009&#8288;–&#8288;2014 |
| **Volunteer president**, free university-prep program for low-income students | Vestibular Cidadão | 2012&#8288;–&#8288;2017 |

</div>

<h3 align="center"><img width="100%" src="assets/section-chronicle.svg" alt="Chronicle" /></h3>

<img width="100%" src="assets/skyline.svg" alt="Golden 3D skyline of my GitHub contributions in the last year, with total, longest streak and best day" />

<h3 align="center"><img width="100%" src="assets/section-connect.svg" alt="Let's Connect" /></h3>

<div align="center">

<a href="mailto:venturelli.dev@gmail.com"><img width="190" src="assets/button-email.svg" alt="Email" /></a>
<a href="https://www.linkedin.com/in/aurelioventurelli/"><img width="190" src="assets/button-linkedin.svg" alt="LinkedIn" /></a>
<a href="https://wa.me/5561993608080"><img width="190" src="assets/button-whatsapp.svg" alt="WhatsApp" /></a>
<a href="https://aurelioventurelli.vercel.app"><img width="190" src="assets/button-portfolio.svg" alt="Portfolio" /></a>

</div>

<br/>

<img width="100%" src="assets/footer.svg" alt="Let's build something real. Brazil, UTC-3, Remote" />
