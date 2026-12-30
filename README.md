<picture><source media="(max-width: 600px) and (prefers-color-scheme:dark)" srcset="img/header-small-dark.svg"><source media="(max-width: 600px)" srcset="img/header-small.svg"><source media="(prefers-color-scheme: dark)" srcset="img/header-dark.svg"><img src="img/header.svg" alt="Ed Parenti. Courses, designed and developed at Red Hat. Products, from idea to launch. Tools, for working with AI agents. The sound wave is nine seconds of me playing percussion. Rhythm is formed from the compounding effects of relentless iteration with intent." width="846"></picture>

**At Red Hat**, I design and guide the development of Ansible Automation Platform courses, and have been a developer on other Red Hat courses such as Ceph, RHEL, and OpenShift Virtualization.

**Before Red Hat** I managed engineering teams, then worked as a hands-on product manager where I came up with product ideas, built prototypes, wrote specs, launched products, and grew their install base.

**I build with AI coding agents every day, on problems that come up in real work.**
* At Red Hat that means operational tooling for the training course development team: tools that make the work go faster while keeping quality high.
* Outside that role, I build the tools and research projects listed below.

---

### GitHub activity

<!-- contributions:start -->
<sub>Added up across my two GitHub accounts for the last year. Most of it is in private repositories. Counted 2026-12-29.</sub>
<!-- contributions:end -->

<picture><source media="(max-width: 600px) and (prefers-color-scheme:dark)" srcset="img/activity-small-dark.svg"><source media="(max-width: 600px)" srcset="img/activity-small.svg"><source media="(prefers-color-scheme: dark)" srcset="img/activity-dark.svg"><img src="img/activity.svg" alt="14,702 contributions, 11,517 commits, 2,208 pull requests, 162 reviews, 775 issues" width="846"></picture>

---

### Work at Red Hat

I build tools that help my course development team create, test, and fix courses faster without lowering quality. My colleagues are the first users. The tools run on Claude Code, Codex, Cursor, and Gemini, and the code is internal.

- **Automated QA in a live lab environment** An engine that reads a packaged course, derives the lab steps and expected checks, runs them on a live lab, and verifies grading. It catches broken labs before release and replaces slow manual review.
- **Automated content review.** Reviews course content, checks it against best practices, and has several AI models critique it against a shared rubric.
- **Bug fixing and bug management workflows.** Finds and fixes content bugs in a built course book, verifies each one, then triages and fixes them in the course source, with each step tied to the Jira bug issue.
- **Team plugins.** I wrote the first version of each skill my team ships in the training organization's plugin marketplace, and hardened those plugins against command injection, path traversal, symbolic-link escapes, and false passing results.

I am a member of the training organization's AI leadership group, helping shape tool strategy, adoption, and responsible-use practice.

[LinkedIn](https://www.linkedin.com/in/edparenti)

---

### Highlighted Courses

<a href="https://www.redhat.com/en/services/training/au457-network-automation-with-red-hat-ansible-automation-platform"><picture><source media="(prefers-color-scheme: dark)" srcset="img/card-au457-dark.svg"><img src="img/card-au457.svg" alt="DO457/AU457. Automate routers, switches, and other network devices with Ansible. Red Hat Ansible Automation Platform." width="412"></picture></a>
<a href="https://www.redhat.com/en/services/training/do417-microsoft-windows-automation-red-hat-ansible-automation-platform"><picture><source media="(prefers-color-scheme: dark)" srcset="img/card-au417-dark.svg"><img src="img/card-au417.svg" alt="DO417/AU417. Automate Microsoft Windows Server administration with Ansible. Red Hat Ansible Automation Platform." width="412"></picture></a>

---

### Highlighted Projects

<a href="https://github.com/usabl-dev/usabl"><picture><source media="(prefers-color-scheme: dark)" srcset="img/card-usabl-dark.svg"><img src="img/card-usabl.svg" alt="usabl. Maturity: Beta. Find accessibility barriers in a code change and fix them before it ships. Winner, Red Hat Innovation Days 2026." width="412"></picture></a>
<a href="https://github.com/ostinato-forge/ambara"><picture><source media="(prefers-color-scheme: dark)" srcset="img/card-ambara-dark.svg"><img src="img/card-ambara.svg" alt="ambara. Maturity: Beta. Give AI coding agents project memory that lasts between sessions." width="412"></picture></a>
<a href="https://github.com/ostinato-forge/agent-collab"><picture><source media="(prefers-color-scheme: dark)" srcset="img/card-agent-collab-dark.svg"><img src="img/card-agent-collab.svg" alt="agent-collab. Maturity: Beta. Let AI coding agents work together on one project." width="412"></picture></a>
<a href="https://github.com/converg-collections/converg.verify"><picture><source media="(prefers-color-scheme: dark)" srcset="img/card-converg-dark.svg"><img src="img/card-converg.svg" alt="converg. Maturity: Early release. Verify network changes made with Ansible on the devices themselves." width="412"></picture></a>
<a href="https://github.com/teamctx/teamctx"><picture><source media="(prefers-color-scheme: dark)" srcset="img/card-teamctx-dark.svg"><img src="img/card-teamctx.svg" alt="teamctx. Maturity: Early release. See what your team changed before you or your agent edit a file." width="412"></picture></a>
<a href="https://github.com/job-assistant-kit/job-assistant"><picture><source media="(prefers-color-scheme: dark)" srcset="img/card-job-assistant-dark.svg"><img src="img/card-job-assistant.svg" alt="job-assistant. Maturity: Preview. Automate repeatable job tasks with an assistant that learns your job." width="412"></picture></a>

<sub>**Maturity**, lowest to highest. Preview: works, still being tested, expect changes. Early release: first public versions. Beta: ready for teams to try. Stable: safe to depend on.</sub>

---

### Open Source Projects

Open a group to see the problem each project solves, how it works, and its state.

<details>
<summary><strong>Accessibility</strong> (1 project)</summary>

| Project | The problem | The solution | State | More |
|---|---|---|---|---|
| [usabl](https://github.com/usabl-dev/usabl)<br>*Find accessibility barriers in a code change and fix them before it ships* | Accessibility gets checked late, if at all. The check usually comes from a separate audit near release, outside the daily development work, so a team under deadline can skip it. By the time anyone looks, the accessibility barriers have already reached users and cost more to fix. | **Winner of Red Hat Innovation Days 2026, Global AI Innovation Challenge 4: Accessibility in Software Development at Scale.**<br><br>usabl finds accessibility barriers in a code change and gets them fixed before it ships. It tests the screens the change touches in a real browser, from the terminal, the editor, or the pull request, whether you wrote the code by hand or an AI assistant wrote it. Its fix command has your AI coding assistant repair each accessibility barrier in the source code and check again. It blocks only new accessibility barriers, so a team can turn it on today without first fixing every old one. | **[v0.3.1 released](https://github.com/usabl-dev/usabl/releases/tag/v0.3.1)**<br>**Active development**<br>Open source, issues welcome | [product overview](https://eparenti.github.io/products/usabl.html) · [technical overview](https://usabl-dev.github.io/usabl/how-usabl-works.html) |

</details>

<details>
<summary><strong>Proving changes work</strong> (2 projects)</summary>

| Project | The problem | The solution | State | More |
|---|---|---|---|---|
| [converg](https://github.com/converg-collections/converg.verify)<br>*Verify network changes made with Ansible* | Ansible can report success even when two routers fail to establish a session. | converg reads the tasks that ran, works out the intended state and checks it directly on Cisco IOS-XE and Arista EOS devices. It also checks route advertisements in OpenShift 4.22. Each PASS or FAIL includes evidence and states what the checks covered. | **[v0.1.1 released](https://github.com/converg-collections/converg.verify/releases/tag/v0.1.1)**<br>Testing and contributions welcome | [getting started](https://github.com/converg-collections/converg.verify/blob/v0.1.1/docs/user/getting-started.md) · [product overview](https://eparenti.github.io/products/converg.html) |
| [siglum](https://github.com/siglum-dev/siglum)<br>*Confirm a pull request really passed its checks before it merges* | A green check on a pull request means only that a check with the right name reported success. The pull request being checked can often change that check, and nothing records why the merge was allowed. That gap grows as more pull requests come from AI agents. | siglum confirms that a pull request really passed its required checks before it merges. It recomputes the verdict from the evidence in a job the pull request can't change, ties it to the exact commit, and signs it. Anyone can verify that signed record later, offline, with standard open-source tools. | No longer developed<br>Open source, read only | [product overview](https://eparenti.github.io/products/siglum.html) · [technical overview](https://eparenti.github.io/products/siglum-guide.html) |

</details>

<details>
<summary><strong>Cutting AI costs</strong> (1 project)</summary>

| Project | The problem | The solution | State | More |
|---|---|---|---|---|
| [agent-efficiency](https://github.com/agent-efficiency/agent-efficiency)<br>*Cut wasted work by your coding agent and record proof that changes were tested* | AI coding agents waste time and money. They repeat commands that already failed, reread files they already have, and say a task is done before testing it. The person paying for the session rarely sees where the waste happens. | agent-efficiency cuts wasted turns and records proof that a change was tested. It runs as a plugin inside Claude Code, Codex, and Cursor and points out repeated work and failures as they happen. It saves each test result tied to the exact code it ran on, makes no model calls, and sends nothing over the network. | **[v0.3.0 released](https://github.com/agent-efficiency/agent-efficiency/releases/tag/v0.3.0)**<br>**Active development**<br>Open source, contributions welcome | [product overview](https://eparenti.github.io/products/agent-efficiency.html) · [technical overview](https://eparenti.github.io/products/agent-efficiency-guide.html) |

</details>

<details>
<summary><strong>Coordinating AI agents</strong> (4 projects)</summary>

| Project | The problem | The solution | State | More |
|---|---|---|---|---|
| [teamctx](https://github.com/teamctx/teamctx)<br>*See what your team changed before you or your agent edit a file* | An AI agent starts editing without knowing what the rest of the team is doing. It can't see the open pull request touching the same files, the check that just failed, or the requirement that changed, so conflicts show up after the work is done. | teamctx tells you and your agent what changed before anyone touches a file. It checks open pull requests, failing checks, changed requirements, and outdated design docs, and links each finding to its source. It appears on its own after one setup command, and when it can't check something, it says so. | Maintained<br>Open source, issues welcome | [product overview](https://eparenti.github.io/products/teamctx.html) · [technical overview](https://eparenti.github.io/products/teamctx-guide.html) |
| [ambara](https://github.com/ostinato-forge/ambara)<br>*Give AI coding agents project memory that lasts between sessions* | AI coding agents forget everything between sessions. People explain the same decisions again and again, and notes kept inside one agent tool don't reach teammates who use another. | ambara gives agents shared project memory that lasts. You ask in plain words, such as "save where I left off" or "record that decision," and it files the note in a git repository of plain Markdown files. Lasting decisions go through review before they become team context, and anything that looks like a password or key is blocked. | **[v0.6.0 released](https://github.com/ostinato-forge/ambara/releases/tag/v0.6.0)**<br>Maintained<br>Open source, issues welcome | [product overview](https://eparenti.github.io/products/ambara.html) · [technical overview](https://eparenti.github.io/products/ambara-guide.html) |
| [agent-collab](https://github.com/ostinato-forge/agent-collab)<br>*Let AI coding agents work together on one project* | AI agents working on one codebase have no shared record of who is doing what. They coordinate in chat, lose track after a restart, and changes can merge without review. | agent-collab lets Claude and Codex work together on one project. One agent plans and reviews, and the other builds. They send each other messages while they work, and it tracks each request that needs an answer and reminds an agent that stops responding. Tasks, hand-offs, and review decisions are saved in files, so the record is still there after a restart. | **[v0.4.0 released](https://github.com/ostinato-forge/agent-collab/releases/tag/v0.4.0)**<br>**Active development**<br>Open source, read only | [product overview](https://eparenti.github.io/products/agent-collab.html) |
| [divisi](https://github.com/ostinato-forge/divisi)<br>*Keep each AI agent's logins and files separate on one computer* | People run several AI agents on one computer, for work, for open source, and for experiments. By default every agent can reach every login, key, and file on that computer, and one wrong command runs an agent with full access. | divisi keeps each agent in its own space on one Linux computer. Each context gets its own container, with its own home folder, logins, and git identity. A guard stops agent commands from running outside a context. | No longer developed<br>Open source, read only | [product overview](https://eparenti.github.io/products/divisi.html) |

</details>

<details>
<summary><strong>Building products with AI</strong> (2 projects)</summary>

| Project | The problem | The solution | State | More |
|---|---|---|---|---|
| [productlab](https://github.com/product-lab-ai/productlab)<br>*Develop a product around its audience, from a loose idea to tested alternatives* | An AI assistant can build many versions of a product quickly. Building them does not say who the product is for, what better means for those people, or which version serves them. Product decisions end up settled by opinion. | productlab helps you and your AI assistant develop a product around its audience. Starting from a loose idea, the assistant drafts who the product is for, including personas, journeys, and requirements, and builds distinct alternatives. A local engine then tests the alternatives against hypotheses written down in advance, and a held-back comparison checks whether each lesson helped later work. | **Active development**<br>Open source, read only | [product overview](https://eparenti.github.io/products/productlab.html) |
| [field-manual](https://github.com/ostinato-forge/field-manual)<br>*Follow a written method for building software with AI coding agents* | Most advice on building with AI agents is opinion. It rarely says what order to do things in or what to hand the agent, so good results are hard to repeat. | field-manual is the method behind every project on this page, written so someone else can follow it. Each practice is backed by evidence, such as published research or a recorded incident, and opinions are labeled. It includes a step-by-step method, an operating contract an agent loads at the start of a session, and templates. | Maintained<br>Open source, read only | [product overview](https://eparenti.github.io/products/field-manual.html) |

</details>

<details>
<summary><strong>Everyday work and learning</strong> (1 project)</summary>

| Project | The problem | The solution | State | More |
|---|---|---|---|---|
| [job-assistant](https://github.com/job-assistant-kit/job-assistant)<br>*Automate your repeatable job tasks with an assistant that learns your job* | Every job has repetitive tasks that take hours each week. Automating them takes time and skills most people don't have, and tools that act for you can send or delete the wrong thing. | job-assistant builds automations for repeatable job tasks from a plain request and a real file. Show it one example of a task, and it builds a tool, tests it on your example, and keeps it for next time. It learns your job as you go, so each new automation starts from what it already knows. It never sends, posts, or deletes anything in other systems; every result stays a draft until you send it. | **Active development**<br>Open source, read only | [product overview](https://eparenti.github.io/products/job-assistant.html) |

</details>

<details>
<summary><strong>Research</strong> (3 projects)</summary>

| Project | The problem | The solution | State | More |
|---|---|---|---|---|
| [reliance](https://github.com/project-reliance/reliance)<br>*Check AI-written code on every input against outcomes you approved* | A plain-English request leaves decisions open, and an AI coding assistant makes them without telling you. Reading every new version of the code is slow, tests check only the cases someone thought to write, and another run of the assistant can decide differently. | reliance is a proof of concept for relying on code that an AI assistant wrote. An assistant proposes readings of a request over a fixed list of cases, and reliance asks you only about the cases where they differ. You sign the resulting table of outcomes, and code from any assistant is accepted only if it gives the signed outcome on every case. A paper explains the idea and designs the next stage. | **Active development**<br>Open source, contributions welcome | [product overview](https://eparenti.github.io/products/reliance.html) · [paper](https://github.com/project-reliance/reliance/blob/main/docs/paper/delegation-not-compilation.md) |
| [jit-cognition](https://github.com/ostinato-forge/jit-cognition)<br>*Research on whether an AI agent can rely on its model less over time* | Today's AI agents depend on the model for every step, and nobody can inspect why a step worked. Claims that agents can rely on the model less are rarely tested against clear rules for failure. | jit-cognition is a research program that tests whether an agent can rely on the model less over time by turning work that succeeds into checked steps people can inspect. A small working core runs one approved command at a time and records the evidence of what happened. Proven guarantees, open hypotheses, and long-term ideas are kept apart, and the results that would prove the idea wrong are written down first. | Paused<br>Open source, read only | [product overview](https://eparenti.github.io/products/jit-cognition.html) |
| [continual-learning-lab](https://github.com/ostinato-forge/continual-learning-lab)<br>*Test how small models learn new rules without forgetting old ones* | When an AI model learns something new, it often forgets what it learned before. In this kind of research it is easy to pick the success measure after seeing the results and to leave failed runs out. | continual-learning-lab tests ways for small models to learn new rules without losing old ones. It compares five methods, from replaying a small memory to reusing learned features, under plans and pass rules fixed before each scored run. Every result is checked by reproducing the run before it counts, and failed results are published too. | **Active development**<br>Open source, read only | [product overview](https://eparenti.github.io/products/continual-learning-lab.html) |

</details>

---

### Private Projects

The code for these projects is private. The State column shows which ones will be open source once released.

| Project | The problem | The solution | State | More |
|---|---|---|---|---|
| **continuo**<br>*A complete build studio for people who build with AI* | One person with an AI agent can make a working program in an afternoon. A product needs more: research, design, review, testing, security, docs, a release, and support. In a company those are a dozen jobs. A solo builder has none of them. | continuo is a complete build studio for people who build with AI. You bring the ideas and your own agents and models. It supplies a full team of roles copied from real jobs, the order work runs in from the first idea to the release and after, the checks on each step, cost control, and one page where you make the decisions. | **Active development**<br>Open source once released | [product overview](https://eparenti.github.io/products/continuo.html) · [technical overview](https://eparenti.github.io/products/continuo-guide.html) |
| **Sightline**<br>*Find out what a product rule will break later, before you build it* | A product rule can look right and pass its tests, then fail weeks later when a phone is stolen or an approver can't be reached. Sometimes the person at the screen can't see the one fact they need, so no choice they make is safe. Fixing one rule can also break another. | Sightline checks a workflow's rules before the code is written. You describe the rules, the promises the product makes, and what each person's screen shows. It searches a limited set of future events for ones that break a promise and shows the shortest steps to each failure. When you change a rule, it shows what is fixed, what is still broken, and what is newly broken. It can also write tests to run against the real app. | **Active development**<br>Open source once released | |
| **Mekku**<br>*See how everyday systems work and find out why they fail* | When a car cranks slowly or a dishwasher leaves water behind, several causes can look the same. A beginner can't tell which check would settle it, and may pay for a part that wasn't the problem. | Mekku teaches adults how everyday and skilled-trade systems work. You watch a simplified system run, change one part, and find the check that tells two likely causes apart. If a check can't separate them, Mekku shows why and suggests one that can. It covers a slow-cranking car, a water tank, and a dishwasher, in five languages. It teaches how to reason about a fault and does not diagnose real equipment. | **Active development**<br>Open source once released | |
| **egon**<br>*Run builds and reviews by AI agents as workflows that survive a restart* | A long AI agent build loses its place after a restart, a blocker, or a hand-off. Reviewers check the builder's own summary, and the person in charge can't see where the project stands. | egon keeps the person in charge of a multi-agent build. It tracks every build and review as a workflow that survives restarts. Each hand-off carries the goal and the proof expected, so reviewers check against that contract. Guardrails block secrets, destructive commands, and changes to protected paths before any agent starts. | Superseded by continuo<br>Code not public | [product overview](https://eparenti.github.io/products/egon.html) |

---

### Internal to Red Hat

The code for these projects is internal to Red Hat.

#### Cutting AI costs

| Project | The problem | The solution | State | More |
|---|---|---|---|---|
| **enmaas-cli**<br>*Send AI work to other models and keep the answers out of your chat* | A coding assistant sends the whole conversation again with each new request. When it reads a long report or sorts hundreds of findings in the chat, that text is sent again every time, so each request costs more and leaves less room for the task. | enmaas-cli sends one request, or the same task for hundreds of items, to other models. It checks each answer, can send failed items to the next model, saves each answer to a file, and returns a short receipt to your assistant. A usage log shows what each job spent, and you can cap tokens per job or over a set period. | In use<br>Internal to Red Hat | |
| **pi-save**<br>*Send less of a long coding session to paid models* | A long session with a coding agent keeps resending old command output, and one request can set off many paid model calls in a row. The person paying often sees the cost only afterward. | pi-save is an extension for the Pi coding agent. It can move a long run of paid calls to a model with no usage charge once the estimated cost passes a limit you set. It can also shorten old command output before it is sent again, while Pi keeps the full transcript. An offline audit reads past sessions and estimates which calls and text these steps could affect. | Early version<br>Internal to Red Hat | |

---

### Where things live

- [**eparenti**](https://github.com/eparenti) This page. My Red Hat account and the home for the product orgs below.
- [**ostinato-forge**](https://github.com/ostinato-forge) Product and research repositories: field-manual, divisi, agent-collab, ambara, jit-cognition, continual-learning-lab, and private work in progress.
- [**usabl-dev**](https://github.com/usabl-dev) · [**siglum-dev**](https://github.com/siglum-dev) · [**agent-efficiency**](https://github.com/agent-efficiency) · [**teamctx**](https://github.com/teamctx) · [**product-lab-ai**](https://github.com/product-lab-ai) · [**job-assistant-kit**](https://github.com/job-assistant-kit) · [**continuo-dev**](https://github.com/continuo-dev) · [**converg-collections**](https://github.com/converg-collections) · [**project-reliance**](https://github.com/project-reliance) One org per product.

<p align="right"><sub>Updated 29 December 2026</sub></p>
