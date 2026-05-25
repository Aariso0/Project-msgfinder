# 📨 MsgFinder

> A locally-run, privacy-first AI assistant that learns from *your* messaging style to surface important messages — and reply to the right people, hands-free.

---

## 🧠 What It Does

MsgFinder builds a **custom neural network trained on your own past WhatsApp (and other app) conversations** to understand what matters to *you specifically*. It runs entirely on your local machine (Intel integrated graphics friendly), keeps all data offline, and includes a **live conversation mode** — like Gemini Live — where you can voice-command it to reply to specific people on your behalf.

The model can be retrained or fine-tuned at any time as your communication patterns evolve.

---

## ⚙️ Tech Stack

| Layer | Technology |
|---|---|
| **Local AI Runtime** | ONNX Runtime · llama.cpp (CPU/iGPU optimised) |
| **Custom Neural Network** | PyTorch (training) → exported to ONNX for inference |
| **Training Data Pipeline** | Python · WhatsApp chat export parser · Obsidian Vault reader |
| **Message Integration** | WhatsApp (via `whatsapp-web.js`) · Extensible connector base |
| **Conversation / Live Mode** | Whisper (STT) · Piper TTS · Local LLM (Mistral 7B / Phi-3 Mini) |
| **Knowledge Store** | Obsidian Vault (Markdown) · SQLite (local message index) |
| **Backend** | FastAPI · Celery · Redis (all local) |
| **Frontend / UI** | React · Tailwind CSS · Electron (desktop wrapper) |
| **Model Editor** | Custom Python CLI + GUI sliders for retraining triggers & preferences |

> **Why ONNX + llama.cpp?**  
> Both are optimised for CPU and Intel integrated graphics (via OpenVINO backend), making MsgFinder run smoothly without a dedicated GPU while keeping everything 100% offline.

---

## 🗂️ Project Structure

```
msgfinder/
│
├── data/
│   ├── raw/
│   │   ├── whatsapp_exports/       # .txt chat exports from WhatsApp
│   │   └── obsidian_vault/         # Symlink or copy of your Obsidian vault
│   ├── processed/
│   │   ├── training_samples.jsonl  # Labelled messages for model training
│   │   └── contact_profiles/       # Per-contact response style snapshots
│   └── sqlite/
│       └── msgfinder.db            # Local message index & user prefs
│
├── neural_network/
│   ├── architecture/
│   │   ├── classifier.py           # Message importance classifier (PyTorch)
│   │   └── reply_style_model.py    # Reply tone/style model per contact
│   ├── training/
│   │   ├── train.py                # Full training run
│   │   ├── finetune.py             # Incremental fine-tune on new data
│   │   └── data_loader.py          # Loads & preprocesses chat exports
│   ├── export/
│   │   └── to_onnx.py              # Export trained model → ONNX for inference
│   └── models/                     # Saved .onnx model files (gitignored)
│
├── parsers/
│   ├── whatsapp_parser.py          # Parses WhatsApp .txt / .zip exports
│   ├── obsidian_parser.py          # Reads Markdown notes from Obsidian vault
│   └── base_parser.py              # Abstract parser (add new apps here)
│
├── integrations/
│   ├── whatsapp_connector.py       # whatsapp-web.js bridge (send/receive)
│   └── base_connector.py           # Abstract class for future app connectors
│
├── conversation_mode/              # Live voice command → auto-reply engine
│   ├── listener.py                 # Whisper STT — always-on wake word loop
│   ├── command_parser.py           # Parses "Reply to [Name] saying [...]"
│   ├── reply_generator.py          # Generates reply using local LLM + style model
│   ├── speaker.py                  # Piper TTS — speaks back confirmations
│   └── allowlist.py                # Strict contact allowlist (replies ONLY to listed contacts)
│
├── model_editor/
│   ├── cli.py                      # CLI to retrain, adjust thresholds, reset model
│   ├── gui.py                      # Simple Tkinter/React GUI for non-technical edits
│   └── preference_schema.json      # User-defined importance rules (editable JSON)
│
├── backend/
│   ├── api/
│   │   ├── routes/
│   │   │   ├── messages.py         # Fetch & classify messages
│   │   │   ├── replies.py          # Trigger / confirm auto-replies
│   │   │   └── preferences.py      # Read/write user preference rules
│   │   └── main.py                 # FastAPI entry point
│   ├── tasks/
│   │   └── scan_messages.py        # Celery background scan task
│   └── config.py                   # Local env & path config
│
├── frontend/
│   ├── src/
│   │   ├── screens/
│   │   │   ├── Dashboard.jsx       # Important messages feed
│   │   │   ├── LiveMode.jsx        # Conversation mode UI
│   │   │   └── ModelEditor.jsx     # Retrain / tune model from UI
│   │   ├── components/
│   │   └── App.jsx
│   └── package.json
│
├── tests/
│   ├── test_classifier.py
│   ├── test_parsers.py
│   ├── test_conversation_mode.py
│   └── test_api.py
│
├── docker-compose.yml              # Optional: containerise backend + redis
├── requirements.txt
├── .env.example
├── README.md
│
├── .gitignore                      # Ignores models/, data/raw/, .env, __pycache__, etc.
├── .gitattributes                  # Line ending rules (LF for Python/JS, CRLF for Windows scripts)
├── .github/
│   ├── ISSUE_TEMPLATE/
│   │   ├── bug_report.md           # Bug report template
│   │   └── feature_request.md      # Feature request template
│   └── PULL_REQUEST_TEMPLATE.md    # PR checklist template
└── CHANGELOG.md                    # Version history & release notes
```

---

## 🔁 How the Neural Network Works

```
Your Chat Exports (WhatsApp / Obsidian)
        │
        ▼
  parsers/ → processed training samples
        │
        ▼
  neural_network/training/train.py   ← retrain anytime
        │
        ▼
  .pt model → export/to_onnx.py → models/*.onnx
        │
        ▼
  ONNX Runtime (CPU / Intel iGPU via OpenVINO)
        │
        ▼
  Live classification of incoming messages
```

The model learns **your definition of important** — not a generic one. Every retrain replaces the previous model. No data ever leaves your machine.

---

## 🎙️ Conversation Mode (Live Reply)

Inspired by Gemini Live. You speak a command, MsgFinder acts on it — but **only for contacts on your allowlist**.

```
You say:  "Reply to Rahul — tell him I'll be there by 7"
              │
              ▼
        Whisper STT transcribes
              │
              ▼
        command_parser.py extracts → contact: Rahul, message intent
              │
              ▼
        allowlist.py checks → Rahul is allowed ✅
              │
              ▼
        reply_generator.py → local LLM + Rahul's style profile → draft reply
              │
              ▼
        You hear confirmation via Piper TTS → confirm → message sent
```

Contacts **not on the allowlist are completely ignored** — no accidental replies.

---

## 🔮 Roadmap

- [ ] WhatsApp chat export parser
- [ ] Custom PyTorch classifier + ONNX export
- [ ] Obsidian vault reader & knowledge injection
- [ ] Live conversation mode (voice → reply)
- [ ] Per-contact reply style personalisation
- [ ] Model editor GUI
- [ ] Telegram & SMS connector
- [ ] OpenVINO backend for Intel iGPU acceleration

---

## 🔒 Privacy

- **100% local** — no cloud APIs, no data uploads
- All models, messages, and training data stay on your machine
- Conversation mode uses local Whisper + local TTS — no audio sent anywhere
- SQLite database is stored locally and never synced

---

## 📄 License

MIT © MsgFinder