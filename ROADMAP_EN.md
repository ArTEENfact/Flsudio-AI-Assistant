# 🗺️ ROADMAP — Local AI Assistant

> **Version:** 2.0 · **Updated:** 24.12.2026  
> **Status:** active development · **Current stage:** 11.0.0 — Intelligent Core, in development  
> **Goal:** a free local AI assistant for Windows that can analyze projects, control FL Studio, search the web, remember conversations, and integrate with other applications.

---

## 📊 Overall progress

| Area | Progress | Completed |
|---|---|---:|
| Core roadmap | **69.2%** | 9 / 13 |
| Toward public release | **56.25%** | 9 / 16 |

**9** stages completed · **3** started (10, 11, 12) · **4** awaiting development.

Percentages are based on the number of fully completed stages, not the amount of work. Completing a stage means its core objective has been met; additional capabilities may move to later stages. Release progress is not a schedule estimate.

**Legend:** ✅ complete · 🟡 in progress · ⚪ planned · 🧪 requires testing in real FL Studio.

| No. | Stage | Status |
|---:|---|---|
| 01 | Setup | ✅ |
| 02 | Model selection | ✅ |
| 03 | Search Engine | ✅ |
| 04 | Tool Calling | ✅ |
| 05 | Web Reader | ✅ |
| 06 | Memory | ✅ |
| 07 | FL Bridge | ✅ |
| 08 | Project Reader | ✅ |
| 09 | FL Controller | ✅ 9.2.1 |
| 10 | Plugin Researcher | 🟡 open Piano Roll automated; plugin research continues |
| 11 | Advanced Controller | 🟡 11.0.0 in development; 50/50 automated tests |
| 12 | GUI | 🟡 basic interface ready |
| 13 | Optimization | ⚪ |
| 14 | Standalone Application | ⚪ |
| 15 | Modular Integration | ⚪ |
| 16 | Public Release | ⚪ |

---

## I. Assistant core

### ✅ 01 — Setup

- [x] Set up Python and IDLE.
- [x] Install Ollama.
- [x] Create the project workspace.

### ✅ 02 — Model selection

- [x] Test Qwen.
- [x] Select a more suitable model.
- [x] Switch to GPT-OSS:20b.
- [x] Enable local response generation without paid APIs.

### ✅ 03 — Search Engine

- [x] Integrate DDGS.
- [x] Implement web search and result retrieval.

### ✅ 04 — Tool Calling

- [x] Connect the model to Python.
- [x] Integrate the search tool.
- [x] Handle tool-call results.

### ✅ 05 — Web Reader

- [x] Download web pages using Requests.
- [x] Extract text using BeautifulSoup.
- [x] Pass page content to the model.
- [x] Generate answers based on retrieved information.

### ✅ 06 — Memory

- [x] Implement short-term memory.
- [x] Implement long-term memory.
- [x] Save information in local storage.
- [x] Implement the `/remember` command.
- [x] Use saved information in conversations.

---

## II. FL Studio integration

### ✅ 07 — FL Bridge

- [x] Create virtual MIDI ports.
- [x] Integrate Python MIDI Scripting.
- [x] Establish two-way communication between Python and FL Studio.
- [x] Pass the PING/PONG test.

### ✅ 08 — Project Reader

- [x] Read the selected mixer track, its name, volume and pan.
- [x] Connect FL Studio MCP to FL Studio.
- [x] Discover available MCP tools (165 at the time of testing).
- [x] Read BPM and mixer track information.
- [x] Retrieve names, pan, `volume_raw`, approximate volume percentages and dB.
- [x] Pass results to the assistant's browser interface.

**Core objective met.** Full inventory analysis of the Channel Rack, effects and plugin parameters continues in stage 10. Discovering 165 tools does not mean they have all been tested in a real project or exposed to the model.

### ✅ 09 — FL Controller

**Last confirmed working version: 9.2.1.**

#### 9.1 — Control and safety

- [x] Connect MCP to the assistant through a separate adapter and worker.
- [x] Implement plans for changing project parameters.
- [x] Implement smart confirmation for major volume, pan and BPM changes.
- [x] Require confirmation for Solo.
- [x] Add `/apply`, `/cancel` and `/revert`.
- [x] Save original values and restore multiple changes in one operation.
- [x] Check project state before making changes.

#### 9.2 / 9.2.1 — Natural language

- [x] Execute commands without requiring `/edit`.
- [x] Use the context of the user's follow-up clarifications.
- [x] Fix interpretation of pan direction and magnitude (e.g., “90% left” → −90%).
- [x] Handle standard Insert names correctly.
- [x] Implement track renaming.
- [x] Test natural-language control, pan clarification, renaming and rollback in real FL Studio.

**Limitations:** `/revert` undoes the last saved operation; automatic Solo rollback is not implemented. Not all envisaged MCP features have confirmed real-world tests. Further Mute/Solo, transport and window controls, where needed, move to stage 11.

### 🟡 10 — Plugin Researcher

**Last confirmed baseline version: 10.5.4 — Native Window Activation. 80 automated tests and real Windows testing passed; automatic reading, supported editing and rollback in the open Piano Roll work even when the FL Studio window is covered. Version 10.6.0 was installed on top; new operations have been tested (see stage 11), but the full previous regression suite has not been rerun.**

#### 10.1 — Plugin inventory and reading

- [x] Prepare an experimental Plugin Inspector implementation.
- [x] Prepare the Plugin Inspector 10.1 installation archive.
- [x] Pass 14 simulated scenarios.
- [x] Prepare version 10.1.1: read mixer sources, map instruments to mixer tracks, read effect chains, improve the prompt, add `/inspect` and more informative IDLE logs.
- [x] Install version 10.1.1 (confirmed by the user).
- [x] Test basic inspector capabilities in real FL Studio on later build 10.2.3: identify instruments and effects.
- [x] Verify instrument-to-track mapping on a real example (Vital → Insert 1; Fruity Reeverb 2 and Fruity Parametric EQ 2 identified).
- [ ] Verify completeness of available parameter reading, names and values; detecting a plugin does not prove that all its parameters can be read.
- [ ] Test inspector limitations in large projects; the experimental implementation limits reading to 12 channels/parameters.
- [x] Record initial real-world results and observed limitations; further testing continues.

#### 10.2 — Project reading, mixed requests and answer quality

- [x] Expand project reading: tempo, mixer sources, effects and active pattern information.
- [x] Handle mixed requests (analyzing and changing a project in one message), with mandatory `/apply` confirmation.
- [x] Add Answer Repair in version 10.2.3 to fix response-generation issues.
- [x] Handle wrong keyboard layouts when recognizing channel names.
- [x] Pass 27 out of 27 simulation tests for build 10.2.3.
- [x] Confirm reading real tempo (85 BPM), Vital, effects and active pattern (index 5, length value 592).
- [x] Confirm a mixed scenario on Insert 3: identify 808 HiHat as its source, plan volume at 60% and pan at −35%, apply after confirmation, and successfully `/revert`.
- [x] Separately analyze MIDI data: 556 notes and 146 quarter-note beats at 74 BPM (about 1:58). This is a separate analysis, not proof of complete note reading directly from FL Studio.
- [ ] Clarify the units of pattern length returned by MCP (observed value 592); do not treat it as bars or beats without verification.
- [ ] Improve answer auditing and handling of cases where the model outputs raw MCP tables.
- [x] Investigate note reading directly from the open Piano Roll; real reading was confirmed in 10.4, with further limitations described below.

**10.2.3 outcome:** the main tested reading and control scenarios work. Simulation and real-world tests are tracked separately; full stability and API coverage are not yet proven.

#### 10.3 — Persistent MCP Connection and 10.3.1

- [x] Identify latency in the previous approach: an individual MCP call could take about 10 seconds.
- [x] Implement a persistent MCP connection instead of opening a connection for each call.
- [x] Test connection recovery and reading the current BPM in real FL Studio.
- [x] Measure latency: repeated MCP calls took 0.105–0.140 s instead of roughly 10 s (about 70–100 times faster).
- [x] Pass 29 automated tests in version 10.3 and 22 tests in version 10.3.1.
- [x] Confirm real track renaming in 10.3.1.
- [x] Identify the main cold-response delay: in 10.5.4, Ollama loading accounted for 94.334 of 101.336 s.
- [ ] Continue optimizing generation and answer quality in other scenarios; responses of about 100, 74 and 51 s were observed in 10.3.1.
- [ ] Run a full regression test of mixed requests, timeouts, clean shutdown and recovery from different errors.

**Outcome:** persistent communication with FL Studio works and the main MCP latency has been eliminated. This accelerates individual calls, not the language model's entire response.

#### 10.4 — Piano Roll: reading MIDI notes

- [x] Add custom export and reading of notes from the open Piano Roll through MCP, checking the freshness of every snapshot.
- [x] Confirm reading a real excerpt with 556 notes, PPQ 96, FL Studio pitch numbers 26–93 and an end at 14,016 ticks (146 quarter-note beats).
- [x] Provide the model with statistics for all notes and individual data for the first 100.
- [x] Pass 13 automated tests for version 10.4.
- [ ] Test reading different instruments and patterns, large projects and scenarios without an open Piano Roll; full access to all notes in the entire project is not confirmed.

#### 10.4.1 — Grounded Answers: faster and more accurate Piano Roll analysis

- [x] Replace costly model self-review and raw data output with structured verified facts and formatting; correct inaccurate pitch names, calculations and musical analysis.
- [x] Pass 36 automated tests.
- [x] Compare the first 100 notes against a MIDI export: 100/100 matched in pitch, position and duration; the checked statistics for the whole excerpt also matched.
- [x] Measure analysis time: 17.7 s instead of 220 s in one test scenario (about 12.4 times faster, without additional costly model auditing).
- [ ] Test analysis time and accuracy on other excerpts and long conversations.

#### 10.5 — Piano Roll editing and automation

This release series covers both Piano Roll research (stage 10) and the beginning of advanced FL Studio control (stage 11).

- [x] Implement note addition and generation, transposition, velocity changes, confirmation and rollback of the last change through `/apply` and `/revert`.
- [x] Confirm basic note addition and successful rollback in real FL Studio; pass 55 automated tests for version 10.5.
- [x] In 10.5–10.5.2, check project identity, active pattern and selected channel, compare original musical data, fix a false rejection when selection changes during scrolling, and display differences between Piano Roll states.
- [x] In 10.5.3, automate action execution through Windows OLE with Piano Roll window identity checking; confirm automatic `/apply` and `/revert` while the window is visible. Abandon unreliable menu navigation and blind control actions.
- [ ] Test all implemented editing operations across different projects, including conflict detection, data preservation and rollback.
- [x] Achieve reliable execution when FL Studio is covered or inactive in the tested 10.5.4 scenario.

#### 10.5.4 — Native Window Activation (stable; complete within stated scope)

- [x] Implement native Windows window activation via Win32 with no AutoHotkey dependency, administrator rights, new Python packages or changes to Windows settings.
- [x] Implement retry attempts, active-window and input-state checks, and restoration of focus to the previous window; never automatically repeat OLE write operations.
- [x] Pass 80 automated Python and integration tests.
- [x] Install the build and test directly on Windows and FL Studio: automatic reading, editing and rollback of the Piano Roll even when a browser covers FL Studio.
- [x] Confirm successful focus recovery on the second attempt after Windows rejects activation during pre-edit reading and rollback; the previous window was restored after all four OLE transactions.
- [x] Test three-note transposition by one semitone, `/apply` and `/revert`; the user confirmed successful rollback (the supplied log excerpt ends at the rollback request).
- [x] Confirm preservation of basic Piano Roll reading and control functions in real-world testing.

**Outcome:** automation of reading, supported editing and rollback in the open Piano Roll is complete. The assistant activates FL Studio itself, performs the operation and returns to chat; AutoHotkey was used only for diagnosis and is not required by the application. Checking a fresh snapshot or execution receipt remains mandatory.

**Support boundaries:** FL Studio must be running and not minimized; the relevant Piano Roll must be open and uniquely identifiable. This is not a headless background API or full access to all musical data in the project. Temporary window activation and mouse movement are allowed; support for minimized windows and all FL Studio versions has not been confirmed.

**Real 10.5.4 measurements:** cold MCP startup — 2.149 s; repeat Piano Roll state read on the MCP side — 0.009 s; other calls — about 0.1 s. Model planning — 3.487 s. First cold response — 101.336 s, including 94.334 s for Ollama loading; after warmup the user reported responses within a minute. These are results from a particular test, not speed guarantees.

#### Further plugin research and understanding (after patterns and Playlist; agreed plan)

- [ ] Expand identification of plugins and their types beyond tested examples.
- [ ] Search official documentation and relevant pages.
- [ ] Research the purpose of available parameters.
- [ ] Explain how effects work to the user.
- [ ] Select settings suited to the user's request.
- [ ] Use the acquired knowledge for future parameter control.

### 🟡 11 — Advanced Controller

- [ ] Expand and test Mute/Solo, playback and FL Studio window controls.
- [ ] Implement safe rollback of additional operation types where possible.
- [x] Investigate MIDI note creation and editing: basic addition and rollback confirmed in 10.5; supported automatic editing and rollback with the window covered confirmed in 10.5.4.
- [x] Implement basic control of the open Piano Roll; detailed results in releases 10.4–10.5.
- [x] Automate reading, supported editing and rollback in the open Piano Roll with native window activation and return to chat; real-world 10.5.4 testing passed.
- [ ] Expand the set of operations tested across different projects; investigate capabilities beyond the open Piano Roll.
- [ ] Implement control of available instrument and effect parameters.
- [ ] Execute complex multi-step commands.
- [ ] Verify API limitations and safe alternative control methods.

#### 10.6.0 — Pattern Controller (20.12.2026)

**Installed and tested on real Windows and FL Studio 2026; 10/10 automated controller tests passed.** The full 10.5.4 suite has not been rerun.

- [x] Create an empty pattern in a verified free slot, select an existing pattern by index or exact name, and rename it; default name — AI Pattern N.
- [x] Check project identity, stopped transport, safe editing availability, Channel Rack contents, pattern list, duplicate names and active pattern.
- [x] Add plans, `/apply` confirmation, `/cancel`, fresh-state verification and result checking; roll back confirmed selection and renaming via `/revert`.
- [x] Add natural language and `/pattern create`, `/pattern select`, `/pattern rename` commands; fix the model repeating the new pattern name in the operation target.
- [x] Test actual creation of Pattern 2, renaming, restoration of the original name, selection of Pattern 1 and return to Pattern 2; each change was verified by reading again.
- [x] Test plans from GPT-OSS:20b for creation and selection by name, unnamed creation and renaming; plans were canceled without writing changes.
- [x] Confirm preservation of earlier BPM, Channel Rack, transport and pattern list reads; MCP still discovers 165 tools, with 31 allowed for reading.
- [x] Separate pattern commands from Playlist clip commands: a combined creation and placement command does not partially create a pattern.
- [ ] Implement and test safe deletion, cloning and rollback of pattern creation; creation cannot currently be undone using `/revert`.
- [ ] Rerun the full regression suite after 10.6.0 integration, test conflicts and different projects.

#### Next substage — Playlist Controller (research and automation)

- [x] Check limitations of the installed MIDI API: no confirmed documented method for creating/moving normal Playlist clips or reading their entire inventory; the Live Clip API relates to Performance Mode, not the normal Playlist.
- [x] Experimentally confirm placement of an existing pattern on Track 2, bar 1, through external UI control; name and position verified visually. This is not a local assistant feature; the test FLP was not saved.
- [x] Check FL's hint when hovering over a clip (position and duration); over an empty cell, position is available. Verify that Live Block/Live Status do not enumerate normal clips.
- [x] Test local Windows OCR (en-US) to recognize track labels and the bar ruler and estimate coordinates of a visible Playlist cell; coordinates depend on the current screenshot. Diagnostics only read the screen and do not control the mouse or write changes.
- [ ] Verify the selected source in the Picker and dynamically recognize the track, bar and free space before acting.
- [ ] Implement window activation and restoration, guarding against target changes, repeated clicks and partial execution of combined commands.
- [ ] Implement controlled clip placement with confirmation and verification of the actual result; do not write changes when uncertain.
- [ ] Investigate full inventory reading, moving and deleting normal clips, and safe rollback; do not treat these as implemented.

**10.6.0 scope:** pattern operations and Playlist diagnostics are confirmed. Automatic clip placement in the local app, pattern deletion/cloning and comprehensive rollback are not implemented. Stage 11 remains in progress.

#### 11.0.0 — Intelligent Core (24.12.2026, in development)

- [x] Updated intelligent core and intent-based request routing.
- [x] Structured musical part generation and score validation before writing.
- [x] Protection of original notes and project identity.
- [x] Plugin documentation research and web search fallbacks.
- [x] 50/50 automated tests passed; a model-generated plan of 16 bars and 64 events passed validation.
- [ ] Complete musical revision tests.
- [ ] Verify the new apply/rollback cycle in real FL Studio.
- [ ] Final acceptance of 11.0.0.

The latest musical test stopped before revision; no write to FL Studio was performed. Playlist automation remains pending.

---

## III. Interface and stabilization

### 🟡 12 — GUI

- [x] Create a basic browser interface with Markdown.
- [x] Integrate FL Studio analysis results and control commands into the interface.
- [x] Add a basic technical developer-mode flag in code (not yet a separate panel).
- [x] Add dark mode and the technical Thinking Monitor stream in IDLE; confirmed working in 10.1.3–10.2.3.
- [ ] Create a full interface design.
- [ ] Add streaming — gradual display of responses.
- [ ] Display tools used and command execution progress.
- [ ] Add assistant settings.
- [ ] Implement a user-facing toggle and separate Developer Mode panel.

**Developer Mode:** the basic Thinking Monitor in IDLE works (think=low); this is not a full user-facing panel. In the future: a separate window with technical logs, errors, tool calls, memory access, search and the model's available thinking stream. Gradual display of normal answers and the full interface remain planned.

#### 12.X — Chat System: separate conversations

**Status:** concept agreed and interface mockup prepared in ChatGPT; implementation has not started. The substage number is temporary.

- [x] Define the concept of independent chats with local storage.
- [ ] Implement a sidebar with a New Chat button, conversation list and date grouping (Today, Yesterday, etc.).
- [ ] Display the selected chat's name and history in the main interface area; provide a local storage indicator.
- [ ] Implement creation, selection, renaming and deletion of separate chats.
- [ ] Store each conversation in a separate local file; restore history between sessions.
- [ ] Isolate context and pending action plans between chats; never automatically apply FL Studio changes when switching chats.
- [ ] Connect independent chat context to shared long-term memory by selectively retrieving relevant facts (stage 13).
- [ ] Allow viewing all history without loading the entire archive into the model's context.
- [ ] Test chat switching, history restoration, context isolation and preservation of existing FL Studio features.

**Mockup:** conversations on the left; selected conversation, input field and Generative UI cards on the right. Local storage and model indicators at the bottom. This is a future interface concept, not a screenshot of an implemented application.

#### 12.X — Generative UI

**Status:** concept defined; implementation has not started. This is a key feature of the future interface, not just response styling. Number 12.X is temporary; the order of GUI substages is not yet agreed.

- [x] Define the concept: the model selects predefined visual components depending on the request.
- [ ] Create a component library, including Lucide/SVG icons, colored statuses and progress indicators.
- [ ] Define a JSON Schema for structured responses and test GPT-OSS:20b's reliability in selecting components.
- [ ] Create an interface rendering module that validates component types, fields and allowed values.
- [ ] Display information cards, tables, diagrams and FL Studio connection states.
- [ ] Add interactive confirmation and cancellation buttons, retaining `/apply`, `/cancel`, `/revert` as fallback controls.
- [ ] Add volume and pan sliders, Mute and preview reset; never modify the project before confirmation.
- [ ] Implement charts and MIDI/Piano Roll visualization; later investigate a dynamic mixer and interactive Piano Roll.
- [ ] Test safety, API limitations, invalid JSON handling and regressions in the existing GUI.

**Proposed architecture:** GPT-OSS:20b → structured JSON → interface renderer → Gradio / HTML / CSS / JS → confirmed action → MCP Adapter → FL Studio. Card data comes from verified tool results. Do not let the model generate and execute arbitrary JavaScript or HTML; use only allowed components and operations. Recheck the plan and project state before applying changes. All technologies are free and run locally; no model fine-tuning is envisaged. The ability to embed particular interactive components in the current Gradio version and structured-response quality still need testing.

**Examples:** mixer analysis card (BPM, active channels, levels, warnings), Insert card with interactive parameters and confirmation buttons. ChatGPT prototypes demonstrate the idea, not implemented features of our application.

### ⚪ 13 — Optimization

- [ ] Optimize RAM and VRAM usage.
- [ ] Speed up response generation.
- [ ] Optimize the system prompt and memory.
- [ ] Improve tool-call accuracy.
- [ ] Handle errors, timeouts and connection interruptions.
- [ ] Strengthen protection against unwanted project changes and unreliable external instructions.
- [ ] Run comprehensive component and regression testing.

#### 13.X — Memory 2.0: multi-level memory (planned)

Basic memory in stage 06 remains complete. The expansion is intended to limit context growth and support separate chats. The substage number is temporary; implementation has not started.

| Level | Purpose |
|---|---|
| Short-term memory | A limited window of the selected chat's most recent messages, for quick access. |
| Summarized memory | A compressed summary of earlier portions of the conversation using local GPT-OSS. |
| Long-term memory | Important facts, preferences and project information in SQLite; content search and selective loading of relevant entries. |
| Conversation archive | Complete history of separate chats in local files, available to the user; not loaded in full into model context. |

- [ ] Limit short-term context using a token budget and automatically summarize older messages.
- [ ] Automatically extract important facts, preferences and project information for long-term memory.
- [ ] Implement relevant fact retrieval in SQLite, separating shared memory from individual chat context.
- [ ] Provide saved-fact and archive management in the future GUI: viewing, editing and deleting entries by the user.
- [ ] Connect archive storage to the stage 12 chat selection system; keep original messages independently of summaries.
- [ ] Provide lossless migration of existing memory and regression tests for commands and history restoration.
- [ ] Test long conversations, context consumption, summary quality and chat isolation.

The file format and exact implementation order still need approval. All memory storage and processing are planned to be local, without paid APIs. Until optimization begins, do not delete or change existing memory; its current size does not require urgent migration. Current priority: acceptance of 11.0.0.

---

## IV. Long-term development

### ⚪ 14 — Standalone Application

- [ ] Eliminate the need to launch IDLE.
- [ ] Create a full Windows application window.
- [ ] Build an `.exe` and manage dependencies.
- [ ] Add application settings and configuration.
- [ ] Integrate Developer Mode.

### ⚪ 15 — Modular Integration

- [ ] Create a universal integration system.
- [ ] Separate the AI core from specific applications.
- [ ] Support connecting and disconnecting modules.
- [ ] Investigate APIs of other applications, including other DAWs.
- [ ] Support multiple applications through one assistant.

### ⚪ 16 — Public Release

- [ ] Run final testing.
- [ ] Prepare documentation.
- [ ] Create an installation system.
- [ ] Check model and dependency licenses.
- [ ] Prepare the project for publication.
- [ ] Release a public version.

---

## 🏗️ Architecture

Simplified logical diagram: solid connections represent existing integration paths; dashed connections represent future paths or unverified experiments. It is not intended to describe every Python call precisely.

```mermaid
flowchart TD
    U[User] --> G[Browser GUI]
    G --> A[Assistant core / Python]
    A <--> L[Ollama / GPT-OSS:20b]
    A --> M[Memory]
    M --> J[(Local storage)]
    A --> S[DDGS / Web Search]
    S --> W[Web Reader]
    A --> C[Control and command confirmation]
    C --> AD[MCP Adapter]
    AD --> WK[MCP Worker]
    MCP[FL Studio MCP] <--> FL[FL Studio]
    A --> PR[Project Reader / MIDI Bridge]
    PR <--> FL
    A --> PI[Plugin Inspector]
    PI --> MCP
    WK --> PC[Persistent MCP Connection 10.3]
    PC --> MCP
    A --> PN[Piano Roll 10.4–10.5]
    PN <--> FL
    PN --> WA[Native Window Activation 10.5.4]
    WA --> FL
    A --> PT[Pattern Controller 10.6.0]
    PT --> PC
    A -.-> PL[Playlist Controller / OCR: experiment]
    PL -.-> FL
    A -.-> R[Generative UI]
    R -.-> G
    R -.-> C
    A -.-> O[Future modules for other applications]
```

Text diagram for editors without Mermaid:

```text
User → GUI → Python core ↔ Ollama / GPT-OSS:20b
              ├─ Memory → local storage
              ├─ DDGS → Web Reader
              ├─ Project Reader / MIDI Bridge ↔ FL Studio
              ├─ Control → MCP Adapter → persistent MCP connection ↔ FL Studio
              ├─ Plugin Inspector (main scenarios tested)
              ├─ Piano Roll (real reading, addition and rollback)
              ├─ Native Window Activation 10.5.4 (FL activation and return to chat confirmed)
              ├─ Pattern Controller 10.6.0 (creation, selection, renaming)
              ├─ Playlist Controller / OCR (diagnostic experiment)
              ├─ Generative UI (planned)
              └─ Other integrations (future)
```

## 📁 Development environment and builds

| Component | Status |
|---|---|
| OS | Windows |
| GPU | RTX 4060, 8 GB VRAM |
| RAM | 32 GB |
| Python | 3.13, IDLE |
| Model | GPT-OSS:20b via Ollama |
| DAW | FL Studio 2026.1.4 |
| Earlier confirmed baseline build | No. 002 — FL Controller 9.2.1 |
| MCP | Persistent connection; 165 tools discovered, 31 read tools allowed; writes go through verified controllers |
| Last confirmed baseline build | 10.5.4 — Native Window Activation; 80 automated tests and real-world testing passed |
| Current installed build | 10.6.0 — Pattern Controller; 10/10 controller tests and real-world testing; full previous regression suite not rerun |
| Next task | Musical revision, real apply/rollback and acceptance of 11.0.0 |

The internal source file list and file locations have been moved to Developer Access. The public roadmap includes only version and capability information.

9.2.1 remains an earlier confirmed baseline. The main 10.2.3 scenarios, persistent connection in 10.3, Piano Roll reading in 10.4–10.4.1 and automated editing in 10.5–10.5.4 have been confirmed by real-world tests within the stated support limits. 10.3.1 was stored in a separate private repository; that does not prove all scenarios work. 10.6.0 has been installed and tested for pattern control; Playlist diagnostics make no writes. The exact source file inventory and internal paths are not published.

---

## 📌 Next working session

**Current checkpoint: 11.0.0 in development. First complete musical revision, real apply/rollback testing and final acceptance; the following tasks remain pending.**

1. Complete the visual Playlist workflow: establish the selected source, dynamically recognize the track/bar, check free space and verify the result; then integrate safe placement with confirmation and protection against repeated writes.
2. After patterns and Playlist, continue Plugin Researcher: identify plugin types, search official documentation, research parameter purposes, explain effects and select settings, then control parameters.
3. Continue expanding Advanced Controller and running regression tests.
4. Develop the GUI, user-facing timing metrics, separate chats and memory optimization.
5. In the future: a standalone Windows application with a separate Thinking Monitor and universal control of other applications.

The tested 10.5.4 and 10.6.0 scenarios do not need to be reimplemented. Preserve modularity, confirmation of significant actions, reversibility where possible, and verification of actual changes.

## 📝 Development log

### 24.12.2026 — Roadmap v2.0 · 11.0.0

Intelligent Core in development: 50/50 automated tests; 16-bar, 64-event plan validated. Real write and rollback acceptance pending. Overall progress unchanged.

### 20.12.2026 — Roadmap v1.9 · 10.6.0 Pattern Controller

| Change | Result |
|---|---|
| Pattern Controller | Pattern creation, selection, renaming, confirmation and rollback of selection/renaming verified in real FL Studio; 10/10 controller tests passed. Creation cannot be rolled back. |
| Natural language | GPT-OSS:20b plans pattern operations; combined creation and clip placement is recognized without partial writes. |
| Compatibility | BPM, Channel Rack, transport and pattern list reads preserved; 165/31 MCP tools, persistent session. The full 10.5.4 test suite was not rerun. |
| Playlist | External clip placement experiment confirmed; OCR diagnostics recognize tracks and bars. Automatic writes are not implemented yet. |
| Next substage | Safe visual Playlist control, then agreed plugin and parameter research. |
| Website | Russian and English versions of the public roadmap, interface, diagrams and log; RU / EN switch; Developer Access preserved. |
| Overall progress | 9/13 and 9/16, unchanged: new substages confirmed, stages 10 and 11 are not yet complete. |

### 19.12.2026 — Roadmap v1.8 · Stable 10.5.4

| Change | Result |
|---|---|
| Real-world 10.5.4 testing | The user confirmed the entire chain: reading, editing, applying and rolling back Piano Roll changes with FL Studio covered by another window. |
| Native Window Activation | A native Win32 mechanism overcame Windows activation failure, activated FL and restored the previous window after all four transactions. AutoHotkey is not required. |
| Stability | 80 automated tests plus real Windows testing. Data freshness and actual execution confirmation remain mandatory. |
| Grounded Answers | Verified structured facts instead of costly model self-review; corrected pitch names, calculations and analysis. |
| MCP | 165 tools discovered, 31 allowed for reading; persistent connection. Repeat Piano Roll state read in the test — 0.009 s on the MCP side alone. |
| Scope | Open Piano Roll automation is complete; FL must be running and not minimized. Full access to the entire project is not confirmed. |
| Overall progress | 9/13 and 9/16, unchanged: a verified substage is complete, but plugin research and advanced controller development continue. Next major stage still to be decided. |

### 19.12.2026 — Roadmap v1.7 · Interim 10.5.4 checkpoint (before real-world verification was accounted for)

| Change | Result |
|---|---|
| 10.3 — Persistent MCP | Real calls took 0.105–0.140 s instead of ~10 s, around 70–100 times faster; reconnection and current BPM confirmed. 29 automated tests. |
| 10.3.1 | 22 automated tests; real renaming works; generation latency and response errors still need attention. Build saved in a private repository. |
| 10.4 — Piano Roll | 556 current notes from the open Piano Roll, PPQ 96, FL Studio pitch numbers 26–93, end at 14,016 ticks; 13 automated tests. |
| 10.4.1 | 36 automated tests; 100/100 notes matched MIDI in pitch, position and duration; one analysis took 17.7 s instead of 220 s (~12.4×). |
| 10.5–10.5.3 | Note editing with confirmation and rollback implemented; addition and rollback tested in real FL Studio; automatic apply and rollback work in 10.5.3. 55 automated tests in 10.5. |
| 10.5.4 — Native Window Activation | Native Win32 window activation without AHK dependency; 80 automated tests passed. Real-world verification was incorporated into Roadmap v1.8 above. |
| Overall progress | 9/13 (69.2%) and 9/16 (56.25%); stage 11 is now marked as started due to confirmed note editing. Stage 10 remains open: plugin research depth and stability are still being tested. |

### 10.12.2026 — Roadmap v1.6 · Checkpoint 10.2.3

| Change | Result |
|---|---|
| Plugin Inspector | Real detection of Vital, mixer effects, instrument-to-track mapping and BPM reading. |
| Pattern analysis | Active pattern and its length can be read; length units still need verification. Full note reading not confirmed. |
| MIDI analysis | 556 notes and a duration of 146 quarter-note beats at 74 BPM analyzed separately. |
| Answer Repair 10.2.3 | Fixed response generation, handled incorrect keyboard layout, mixed requests with mandatory confirmation. 27/27 simulation tests. |
| Real control verification | Mixed request on Insert 3: 808 HiHat source, 60% volume, −35% pan, successful apply and rollback. |
| Known limitations | MCP latency around 10 s, occasional raw tables, stricter auditing needed, full note reading not yet confirmed. |
| Next substage | 10.3 — Persistent MCP Connection. |
| Overall progress | 9/13 and 9/16, unchanged: stage 10 continues. |


### 10.12.2026 — Roadmap v1.5

| Change | Result |
|---|---|
| Chat System | Separate GUI substage: sidebar mockup, date grouping, local file for each conversation, independent context and shared memory connection. Concept only. |
| Memory 2.0 | Clarified automatic fact extraction, memory management via the GUI and safe migration with history preserved. |
| Overall progress | 9/13 and 9/16, unchanged. Plugin Inspector 10.1.1 remains the current priority. |

### 10.12.2026 — Roadmap v1.4

| Change | Result |
|---|---|
| Chat System | Expanded stage 12: separate local histories, chat selection in the GUI, context isolation. Planned only. |
| Memory 2.0 | Added four-level memory concept to stage 13; basic stage 06 remains complete. |
| Overall progress | 9/13 and 9/16, unchanged; current priority retained. |

### 09.12.2026 — Roadmap v1.3

| Change | Result |
|---|---|
| Roadmap Dashboard | Smooth progress bars; automatic publication via GitHub Actions. |
| Developer Access | Private notes available after local encryption and uploading the encrypted file; the password is not stored on the site. |
| Public documentation | Internal names and paths removed from current files. Old commit history was not cleared. |
| Overall progress | 9/13 and 9/16, unchanged. |


### 09.12.2026 — Roadmap v1.1 → v1.2

| Change | Result |
|---|---|
| Plugin Inspector 10.1.1 | Version installed; added mixer source reading, channel-to-mixer mapping, effect chain reading, `/inspect`, improved prompt and logs. Real-world testing pending. |
| Generative UI | Added substage 12.X: structured responses, visual components and safe interactive control. Concept only. |
| Roadmap | Markdown remains the data source; standalone interactive HTML version and update generator added. |
| GitHub / ChatGPT | ✅ Test marker: ChatGPT read project files and made this change directly in the repository. 09.12.2026. |
| Overall progress | 9/13 (69.2%) and 9/16 (56.25%); no newly completed stages. |

**Next step:** test 10.1.1 in FL Studio. Generative UI does not change the current priority.

### 08.12.2026 — Roadmap v1.0 → v1.1

| Change | Result |
|---|---|
| Initial roadmap v1.0 | 7 of 13 stages completed (53.8%); Project Reader in progress |
| Project Reader | MCP connected, 165 tools discovered, project reading confirmed; stage 8 completed |
| FL Controller 9.1 | Change plans, confirmations, `/apply`, `/cancel`, `/revert`, saving initial parameters |
| FL Controller 9.2.1 | Natural language control, follow-up context, −90% pan, renaming and rollback confirmed; stage 9 completed |
| File collection | Build No. 002 with 9 source files recorded |
| Plugin Inspector 10.1 | Archive prepared, 14 simulation scenarios passed; real-world tests not confirmed |
| Roadmap v1.1 | Moved to a standalone Markdown file; progress 9/13 (69.2%) and 9/16 (56.25%) |

**Open questions:** real 10.1 compatibility, depth of plugin reading and inspector limits; coverage of remaining control commands; limitations of automatic Solo rollback.

---

## 📐 Roadmap maintenance rules

- The Russian Markdown is the primary roadmap. `ROADMAP_EN.md` is its synchronized English translation. The `python build_roadmap.py` command generates both HTML versions; source files and generator must be in the same folder. HTML is not an independent source of status information.
- Do not publish internal source names and paths, passwords or unencrypted private notes. Use only the encrypted file for Developer Access.
- When updating Markdown, synchronize the English version and regenerate both HTML pages. Update existing sections rather than creating a new full plan in chat.
- After a work session, update statuses, checkboxes, percentages, build versions, the next task and the development log.
- Distinguish features implemented in code, passed in simulation and verified by the user in the real application.
- Do not mark unfinished or untested stages as fully complete.
- Verify API capabilities using documentation; tool availability is not a guarantee that it works.
- Use free technologies without paid APIs; preserve modularity and previously implemented features.
- Provide full code when modifying Python scripts. Maintain source files and test archives separately from the roadmap.
- Incorporate new ideas into the relevant stages; record major scope changes in the log. Moving remaining advanced features from completed stages 8–9 to stages 10–11 in version 1.1 was an editorial clarification, not a claim of implementation.
- Do not use Deep Research without an explicit request.

*Roadmap v2.0 · 24.12.2026 · 11.0.0 in development.*
