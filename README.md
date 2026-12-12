# 🤖 NovaBot Pro — Rule-Based Conversational Assistant

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![GUI](https://img.shields.io/badge/GUI-Tkinter%20Light--Mode-indigo)
![Internship](https://img.shields.io/badge/CodeAlpha-Task%204-success)
![License](https://img.shields.io/badge/License-MIT-green)

**NovaBot Pro** is a modern, light-mode desktop conversational assistant built with Python and Tkinter for **Task 4 of the CodeAlpha Python Programming Internship**. Beyond basic console input/output, it pairs a multi-intent rule-based NLP engine (`if-elif-else`, regex pattern matching, and safe arithmetic evaluation) with a full multi-user authentication system, circular profile photo avatars, persistent per-user chat history, and `.TXT` transcript exports.

---

## ✨ Key Features

### 🔐 1. Multi-User Authentication & Profile System
* **Split-Screen Auth UI:** Clean sign-in and account registration screens with a `Show` / `Hide` password toggle.
* **SHA-256 Password Security:** User credentials are hashed via Python's built-in `hashlib` before saving locally.
* **Custom Circular Photo Avatars:** Upload `.png`, `.jpg`, `.jpeg`, `.webp`, or `.bmp` images with automatic EXIF rotation correction (`ImageOps.exif_transpose`), 4x supersampled anti-aliased circular masking, `↻ Rotate` (90° clockwise), and `Remove` controls.
* **Personalized Greetings:** NovaBot dynamically uses the logged-in user's display name throughout conversations.
* **Built-in Demo Account:** Pre-configured `demo` / `1234` login for instant testing and video walkthroughs.

### 💬 2. Modern Light-Mode Chat Studio
* **Dual-Aligned Chat Bubbles:** Timestamped user bubbles (right-aligned indigo) and bot response cards (left-aligned white) inside a smooth scrollable canvas.
* **One-Click Quick Prompt Chips:** Instant suggestion chips (`Hello!`, `What is the time?`, `Today's date`, `24 * 15`, `Python tip`, `CodeAlpha info`, `Tell me a joke`, `Bye`) for effortless interaction.
* **Persistent Per-User History (`novabot_users.json`):** Automatically saves each user's conversation history across sessions, with options to clear or export transcripts.

### 🧠 3. Multi-Intent Rule-Based Engine (`NovaBotEngine`)
* **Greetings & Small Talk:** Responds naturally to `"hello"`, `"hi"`, `"how are you"`, `"thanks"`, and `"bye"`.
* **Live System Time & Date:** Fetches formatted system clock time and calendar date on demand.
* **Safe Math Expression Evaluator:** Computes inline arithmetic expressions (e.g., `24 * 15`, `calculate 144 / 12 + 5`) safely with zero-division handling.
* **Knowledge & Developer Utilities:** Built-in intents for CodeAlpha internship guidelines, Python best-practice tips, programming jokes, and developer motivation.

### 📄 4. One-Click Chat Transcript Export
* **Formatted `.TXT` Export:** Save the entire timestamped conversation history with user metadata to a clean text report.

---

## 🛠️ Tech Stack & Libraries Used

| Category | Technology / Module | Purpose |
| :--- | :--- | :--- |
| **Core Language** | Python 3.10+ | Conversational rule routing, regex matching, and state management |
| **Desktop GUI** | `tkinter` | Light-mode split-screen auth, chat bubbles, quick chips, and profile UI |
| **NLP & Rule Engine** | `re`, `random`, `if-elif-else` | Intent detection, arithmetic parsing, and varied response selection |
| **Image Processing** | `Pillow` (`PIL`) | EXIF auto-orientation, circular avatar cropping, and rotation |
| **Persistence & Security** | `json`, `hashlib`, `pathlib`, `datetime` | Local user storage, SHA-256 hashing, and message timestamps |

---

## 🏗️ System Architecture

```text
+-----------------------------------------------------------------------+
|                       1. AUTHENTICATION LAYER                         |
|   • Split-Screen Sign In / Sign Up UI                                 |
|   • SHA-256 Credential Verification & Active User Session             |
+-----------------------------------+-----------------------------------+
                                    |
                                    v
+-----------------------------------------------------------------------+
|                    2. RULE-BASED NLP ENGINE                           |
|   • Input Sanitizer (.strip().lower())                                |
|   • Intent Router (if-elif-else + Regex Patterns):                    |
|     - Greetings, Identity & Farewell ({first_name} personalization)   |
|     - Live Clock Time, Calendar Date & Safe Math Evaluator            |
|     - CodeAlpha FAQ, Python Tips, Jokes & Motivation                  |
+-----------------------------------+-----------------------------------+
                                    |
                    +---------------+---------------+
                    v                               v
+-----------------------------------+   +-------------------------------+
|      3. CHAT & PROFILE UI         |   |   4. PERSISTENCE & EXPORT     |
|   • Scrollable Chat Bubble Feed   |   |   • novabot_users.json        |
|   • Quick Prompt Suggestion Chips |   |   • avatars/<user>_avatar.png |
|   • Circular Photo Avatar Editor  |   |   • Timestamped .TXT Export   |
+-----------------------------------+   +-------------------------------+
```

---

## 📁 Project Structure

```text
CodeAlpha_BasicChatbot/
├── chatbot_gui.pyw        # Main Light-Mode Conversational Chatbot Application
├── novabot_users.json     # Auto-generated user profiles & saved chat histories
├── avatars/               # Auto-generated directory storing circular user avatars
└── README.md              # Project documentation
```

---

## 🚀 Getting Started

### 1. Prerequisites
Ensure **Python 3.10 or higher** is installed on your system.

### 2. Clone the Repository
```bash
git clone https://github.com/<your-username>/CodeAlpha_BasicChatbot.git
cd CodeAlpha_BasicChatbot
```

### 3. Install Optional Dependency (For Circular Profile Picture Cropping)
```bash
pip install pillow
```
> *Note: If `Pillow` is not installed, the app still runs smoothly and renders circular user-initial avatars.*

### 4. Run the Application
```bash
python chatbot_gui.pyw
```

---

## 📖 Quick Usage Guide

1. **Sign In:** Log in using the pre-configured demo account (`Username: demo`, `Password: 1234`) or click **Create an account** to register a new profile.
2. **Start Chatting:** Type a message in the composer bar or click any quick prompt chip (`Hello!`, `24 * 15`, `Python tip`, `CodeAlpha info`, `Tell me a joke`) to interact with NovaBot.
3. **Customize Profile:** Click **My Profile** (or your top-right avatar) to upload, rotate, or remove your profile photo and update your display name or bio.
4. **Export Conversation:** Click **💾 Export Chat (.TXT)** in the top bar of the Chat Studio to save your conversation transcript.

---

## 🎓 Internship Acknowledgment

Developed as part of the **CodeAlpha Python Programming Internship** (Task 4: *Basic Chatbot*).
* **Repository:** `CodeAlpha_BasicChatbot`
* **Organization:** [@CodeAlpha](https://www.codealpha.tech)

---

## 📝 License

This project is open-source and available under the [MIT License](LICENSE).