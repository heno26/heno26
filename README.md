<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <img alt="Mohammed El-Henawi: cybersecurity and software development. Aspiring SOC and Incident Response Analyst. Signal, evidence, decision: AI assists, humans decide." src="assets/hero-light.svg" width="100%">
</picture>

<p align="center">
  <a href="#flagship"><b>Flagship</b></a> &nbsp;·&nbsp;
  <a href="#selected-projects"><b>Projects</b></a> &nbsp;·&nbsp;
  <a href="#technology"><b>Technology</b></a> &nbsp;·&nbsp;
  <a href="#education-and-training"><b>Education</b></a> &nbsp;·&nbsp;
  <a href="#contact"><b>Contact</b></a>
</p>

## Security tooling, and the software behind it

I'm a cybersecurity student in Cairo, aiming for a **SOC / Incident Response Analyst** role.
The problem I keep returning to: how can automation and local AI shorten an analyst's triage
*without* replacing their judgement? My flagship project answers it with a lab where every alert
is checked against SIEM evidence before a model sees it, and every response is simulated and
gated by human approval.

The same habits carry into my web work: React and Supabase applications (a security dashboard,
a booking platform, a store) built with tests, written limits and honest demos.

**Open to:** SOC and incident-response roles · technical internships · security-automation projects · relevant freelance software development

---

## Flagship

### AI-Assisted SOC Automation & Full Incident Response Capstone

*Digital Egypt Pioneers Initiative (DEPI) · Cyber Security Incident Response Analyst track*
&nbsp;→&nbsp; **[View the repository](https://github.com/heno26/DEPI-AI-SOC-Capstone)**

A local-first, four-week SOC lab that carries a security alert from SIEM detection to a documented
incident-response outcome, with evidence checks and human approval wherever AI is involved.
No data leaves the machine.

<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/metrics-dark.svg">
  <img alt="At a glance: four integrated weeks, three local LLMs benchmarked, 19 correlated cases, 26 of 26 integration tests and 20 of 20 dashboard API tests passed in the final recorded run." src="assets/metrics-light.svg" width="640">
</picture>
</p>

<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/pipeline-dark.svg">
  <img alt="Pipeline in seven steps: replayed datasets, OpenObserve SIEM with five SQL detection rules, authenticated webhook receivers, an evidence check that re-queries the SIEM, local LLM triage, SOAR playbooks, then human validation in a Flask analyst dashboard. Responses are simulated only." src="assets/pipeline-light.svg" width="640">
</picture>
</p>

**What it demonstrates**

- **Evidence before AI.** Receivers re-query OpenObserve for every webhook alert before the local model is asked, and unsupported claims are flagged for analyst review.
- **Model selection by testing.** Llama 3.2 3B, Mistral 7B and Phi-3 Mini were compared on 13 synthetic SOC cases, with manual accuracy and hallucination review, before Mistral 7B was chosen.
- **Auditable automation.** Two SOAR designs: a dispatcher (4 playbooks, idempotent tickets, append-only audit log) and an orchestrator (5 playbooks, typed approval bound to a plan hash, simulated responses with receipts).
- **A full incident-response outcome.** 19 correlated cases, 192 timeline events, 66 observables and 62 response items, mapped to MITRE ATT&CK and a NIST / SANS lifecycle, in a Flask dashboard with salted-hash accounts, CSRF tokens and login lockout.

`Python` `PowerShell` `Ollama` `OpenObserve` `Flask` `MITRE ATT&CK` `NIST SP 800-61` `SANS PICERL`

> **Scope, stated plainly.** This is an educational lab on replayed public and lab datasets, not a
> production SOC. No response action is executed. Weeks 2 to 4 exchange data through files. A fresh
> live end-to-end alert was not exercised in the final run. Test counts are those recorded in the
> repository's own documentation for its final Windows lab run.

---

## Selected projects

<table>
<tr>
<td width="84" valign="top"><img src="assets/tile-cyberwatch.svg" width="72" alt=""></td>
<td valign="top">
<b>02 · CyberWatch</b><br>
React-based cybersecurity operations dashboard: alert triage, incident workflows, device risk and threat-intel views on simulated data.<br>
<sub><b>Demonstrates:</b> security-domain modelling, reducer and selector state design, accessible light and dark theming.</sub><br>
<code>React 19</code> <code>Recharts</code> <code>React Router</code> <code>Vite</code><br>
<a href="https://github.com/heno26/cyberwatch-react-dashboard">Repository</a> · <a href="https://heno26.github.io/cyberwatch-react-dashboard/">Live demo</a>
</td>
</tr>
<tr>
<td width="84" valign="top"><img src="assets/tile-portfolio.svg" width="72" alt=""></td>
<td valign="top">
<b>03 · Personal Portfolio</b><br>
Professional portfolio site with honest status labels, project case studies and CI deployment to GitHub Pages.<br>
<sub><b>Demonstrates:</b> front-end engineering with component tests, linting and a documented deployment workflow.</sub><br>
<code>React 19</code> <code>Vite</code> <code>Vitest</code> <code>GitHub Actions</code><br>
<a href="https://github.com/heno26/portfolio">Repository</a> · <a href="https://heno26.github.io/portfolio/">Live site</a>
</td>
</tr>
<tr>
<td width="84" valign="top"><img src="assets/tile-serviceflow.svg" width="72" alt=""></td>
<td valign="top">
<b>04 · ServiceFlow</b><br>
Business management and booking platform: guest booking wizard, role-based admin dashboard, invoices and a customer portal.<br>
<sub><b>Demonstrates:</b> full-stack architecture and access-control design. Demo mode is tested (18 automated tests); the Supabase schema, RLS policies and Edge Function are written but not yet verified against a live project.</sub><br>
<code>React 19</code> <code>TanStack Query</code> <code>zod</code> <code>Supabase</code><br>
<a href="https://github.com/heno26/serviceflow-business-platform">Repository</a> · <a href="https://heno26.github.io/serviceflow-business-platform/">Live demo</a>
</td>
</tr>
<tr>
<td width="84" valign="top"><img src="assets/tile-velora.svg" width="72" alt=""></td>
<td valign="top">
<b>05 · VELORA</b><br>
E-commerce application with a storefront (search, filters, cart, checkout, accounts) and an admin dashboard for products and orders.<br>
<sub><b>Demonstrates:</b> delivery at application scale, with documented Supabase setup and security headers. Runs in Demo Mode.</sub><br>
<code>React</code> <code>Supabase</code> <code>Recharts</code> <code>Vite</code><br>
<a href="https://github.com/heno26/velora-ecommerce">Repository</a>
</td>
</tr>
<tr>
<td width="84" valign="top"><img src="assets/tile-flowtask.svg" width="72" alt=""></td>
<td valign="top">
<b>06 · FlowTask Pro</b><br>
Vanilla JavaScript productivity app: Kanban board, task list, calendar and analytics with local persistence and JSON backup.<br>
<sub><b>Demonstrates:</b> fundamentals without a framework: ES modules, drag and drop, a hand-built calendar on the Date API.</sub><br>
<code>JavaScript</code> <code>HTML</code> <code>CSS</code><br>
<a href="https://github.com/heno26/flowtask-pro-vanilla-js">Repository</a> · <a href="https://heno26.github.io/flowtask-pro-vanilla-js/">Live demo</a>
</td>
</tr>
</table>

<sub>Demos run on simulated or locally seeded data. Nothing here is a production deployment.</sub>

---

## Technology

<table>
<tr>
<td width="56" valign="top"><img src="assets/icon-security.svg" width="36" alt=""></td>
<td valign="top"><b>Security operations</b><br>OpenObserve · SIEM · SOAR · detection rules · MITRE ATT&amp;CK · incident response</td>
</tr>
<tr>
<td width="56" valign="top"><img src="assets/icon-automation.svg" width="36" alt=""></td>
<td valign="top"><b>Security automation and AI</b><br>Python · PowerShell · Ollama · local LLMs · Flask · evidence validation</td>
</tr>
<tr>
<td width="56" valign="top"><img src="assets/icon-software.svg" width="36" alt=""></td>
<td valign="top"><b>Software development</b><br>JavaScript · React · HTML · CSS · Vite · Supabase</td>
</tr>
<tr>
<td width="56" valign="top"><img src="assets/icon-engineering.svg" width="36" alt=""></td>
<td valign="top"><b>Engineering and quality</b><br>Git · GitHub · GitHub Actions · Vitest · testing · technical documentation</td>
</tr>
<tr>
<td width="56" valign="top"><img src="assets/icon-networking.svg" width="36" alt=""></td>
<td valign="top"><b>Networking</b><br>Networking fundamentals · Cisco Packet Tracer · CCNA studies</td>
</tr>
</table>

---

## Education and training

**Academic education**
- B.Sc. in Cybersecurity, Arab Open University (expected July 2028)

**Completed courses**
- Cisco Networking Academy: Introduction to Cybersecurity; Networking Basics
- AMIDEAST English Level 12 (C1 / Advanced)

**Ongoing training**
- DEPI, Cyber Security Incident Response Analyst track (capstone awaiting academic defense)
- Cisco CCNA studies (not yet certified)

**Current technical development**
- SOC analyst workflows · incident response practice · Linux for security · network traffic analysis · SIEM concepts · security investigation practice

---

## Contact

**Looking for:** cybersecurity and SOC / incident-response roles · technical internships · security-automation projects · relevant freelance software development.

[**LinkedIn**](https://www.linkedin.com/in/mohammed-el-henawi-2626602bb) &nbsp;·&nbsp;
[**Portfolio**](https://heno26.github.io/portfolio/) &nbsp;·&nbsp;
[**Email**](mailto:mohammedelhenawi2@gmail.com)

<sub>Visuals on this page are original SVGs generated by <a href="tools/generate_assets.py"><code>tools/generate_assets.py</code></a>.</sub>
