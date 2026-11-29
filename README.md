<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <img alt="Mohammed El-Henawi: cybersecurity and software development. Aspiring SOC and Incident Response Analyst, Cairo, Egypt." src="assets/hero-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://heno26.github.io/portfolio/"><b>Portfolio</b></a> &nbsp;·&nbsp;
  <a href="https://www.linkedin.com/in/mohammed-el-henawi-2626602bb"><b>LinkedIn</b></a> &nbsp;·&nbsp;
  <a href="mailto:mohammedelhenawi2@gmail.com"><b>Email</b></a> &nbsp;·&nbsp;
  <a href="#featured-work"><b>Featured work</b></a>
</p>

## About

I'm a cybersecurity student in Cairo, working toward a **SOC / Incident Response Analyst** role.
My security work centres on one question: how can automation and AI speed up an analyst's day
*without* taking the decision away from them? Everything I build in that space keeps evidence
verifiable, actions auditable, and a human in charge.

I also build complete web applications in React and Supabase. Knowing how software is put
together helps me investigate it, and it lets me ship tools of my own: dashboards, booking
systems, stores.

## What I work on

**Cybersecurity**

- SIEM detection rules and alert triage
- Evidence-verified, AI-assisted analysis with local models
- Incident-response lifecycle (NIST SP 800-61, SANS PICERL)
- MITRE ATT&CK mapping and incident timelines
- SOAR playbooks with human approval
- Networking foundations (Cisco coursework, CCNA in progress)

**Software development**

- React 19, JavaScript, Vite, React Router
- Supabase: Postgres schemas, row-level security, Edge Functions
- Python automation and Flask applications
- Forms and data layer: TanStack Query, react-hook-form, zod
- Testing with Vitest, linting, GitHub Actions deployment
- Vanilla JavaScript without a framework

---

## Featured work

### 1. AI-Assisted SOC Automation & Full Incident Response Capstone

**[DEPI-AI-SOC-Capstone](https://github.com/heno26/DEPI-AI-SOC-Capstone)** · Digital Egypt Pioneers Initiative (DEPI), Cyber Security Incident Response Analyst track

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/pipeline-dark.svg">
  <img alt="Pipeline: replayed datasets feed an OpenObserve SIEM; authenticated webhook receivers re-check each alert against SIEM records; a local LLM produces a triage report; SOAR playbooks create tickets and simulated responses; a human validates every decision in a Flask analyst dashboard." src="assets/pipeline-light.svg" width="100%">
</picture>

A four-week capstone that builds a local, privacy-preserving SOC workflow, from model evaluation
to a full incident-response exercise. **Guiding principle: AI assists, humans decide.**

- **Local AI evaluation.** Benchmarked Llama 3.2 3B, Mistral 7B and Phi-3 Mini on 13 synthetic SOC test cases through Ollama, with accuracy review and hallucination analysis.
- **SIEM and detection.** OpenObserve with five SQL detection rules and authenticated webhooks.
- **Evidence before AI.** Python receivers re-query the SIEM to verify each alert before the model sees it, and results are flagged for human validation.
- **Two SOAR approaches.** A ticketing dispatcher (4 playbooks, append-only audit log) and a human-approved scenario orchestrator (5 playbooks, simulated responses).
- **Incident response.** 19 correlated cases taken through a NIST / SANS lifecycle and presented in a Flask analyst dashboard with salted-hash accounts, CSRF protection and login lockout.

> **Scope, stated plainly.** This is an educational lab run on replayed public and lab datasets,
> not a production SOC. Response actions are simulated and none are executed. Weeks 2 to 4 hand
> data to each other through files. A fresh live end-to-end alert was not exercised in the final test run.

`Python` `Ollama` `OpenObserve` `Flask` `PowerShell` `MITRE ATT&CK` `NIST / SANS IR`

---

### More projects

**2. [CyberWatch](https://github.com/heno26/cyberwatch-react-dashboard)** · [live demo](https://heno26.github.io/cyberwatch-react-dashboard/)<br>
A security-operations dashboard: searchable alerts with timelines and analyst notes, incident<br>
workflows, device risk scores, a static threat-intel table and 14-day analytics. Entirely front-end<br>
with seeded, simulated data; it is a portfolio project, not a security product.<br>
*Shows security domain modelling and UX, state management with reducers and selectors, and accessible light/dark theming.*<br>
`React 19` `Recharts` `React Router` `Vite`

**3. [Portfolio site](https://github.com/heno26/portfolio)** · [live site](https://heno26.github.io/portfolio/)<br>
My professional site, built so a recruiter can judge it quickly: no fake skill bars, no invented<br>
telemetry, and anything unfinished is labelled as such.<br>
*Shows component testing, linting, CI/CD to GitHub Pages and careful, honest content design.*<br>
`React 19` `Vite` `Vitest` `GitHub Actions`

**4. [ServiceFlow](https://github.com/heno26/serviceflow-business-platform)** · [live demo](https://heno26.github.io/serviceflow-business-platform/)<br>
Appointment scheduling and business management for service businesses: a public booking<br>
wizard, a role-based admin dashboard, invoices and a customer portal. The hosted demo runs on<br>
seeded local data. The Supabase schema, RLS policies and Edge Function are written and included,<br>
but have **not yet been verified against a live project**.<br>
*Shows full-stack architecture, access-control design and schema validation.*<br>
`React 19` `TanStack Query` `zod` `Supabase`

**5. [VELORA](https://github.com/heno26/velora-ecommerce)**<br>
A fictional e-commerce store with catalogue search and filters, cart, checkout, customer<br>
accounts and a complete admin dashboard. It runs with no setup in Demo Mode, and the Supabase<br>
backend and security headers are documented.<br>
*Shows scale of delivery: a storefront and an admin product-and-order workflow.*<br>
`React` `Supabase` `Recharts` `Vite`

**6. [FlowTask Pro](https://github.com/heno26/flowtask-pro-vanilla-js)** · [live demo](https://heno26.github.io/flowtask-pro-vanilla-js/)<br>
A Kanban, task-list, calendar and analytics workspace in plain HTML, CSS and JavaScript:<br>
drag-and-drop, a hand-built calendar, validated JSON backup and restore.<br>
*Shows fundamentals: native ES modules, the Date and Drag-and-Drop APIs, and no framework.*<br>
`JavaScript` `HTML` `CSS`

<sub>Demos use simulated or locally seeded data. Nothing here is a production deployment.</sub>

---

## Technology

| | |
|---|---|
| **Security** | OpenObserve · SQL detection rules · MITRE ATT&CK · NIST SP 800-61 · SANS PICERL · SOAR playbooks |
| **AI and automation** | Ollama · Mistral 7B · prompt design and output validation · Python · PowerShell |
| **Web** | React · JavaScript · Vite · React Router · TanStack Query · Supabase · Flask |
| **Quality and delivery** | Vitest · oxlint · GitHub Actions · GitHub Pages |
| **Networking** | Cisco Networking Academy coursework · CCNA (in progress) |

## Education and training

- **B.Sc. in Cybersecurity**, Arab Open University (expected July 2028)
- **DEPI**, Cyber Security Incident Response Analyst track
- **Cisco Networking Academy**: Introduction to Cybersecurity and Networking Basics (completed)
- **Cisco CCNA** (in progress)
- **AMIDEAST** English Level 12, C1 / Advanced (completed)

## Currently learning

Linux for security · network traffic analysis · SIEM concepts · detection engineering · security investigation practice

---

## Contact

I'm looking for junior SOC and incident-response opportunities, security internships, and
freelance web projects.

[**LinkedIn**](https://www.linkedin.com/in/mohammed-el-henawi-2626602bb) &nbsp;·&nbsp;
[**Portfolio**](https://heno26.github.io/portfolio/) &nbsp;·&nbsp;
[**mohammedelhenawi2@gmail.com**](mailto:mohammedelhenawi2@gmail.com)
