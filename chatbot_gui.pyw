import tkinter as tk
from tkinter import messagebox, filedialog
import re
import json
import random
import hashlib
from pathlib import Path
from datetime import datetime

try:
    from PIL import Image, ImageDraw, ImageOps, ImageTk
    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False

BASE_DIR = Path(__file__).parent
DATA_FILE = BASE_DIR / "novabot_users.json"
AVATAR_DIR = BASE_DIR / "avatars"


def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


class NovaBotEngine:
    """Rule-based conversational engine using if-elif-else, regex & random responses."""

    JOKES = [
        "Why do Python programmers prefer dark mode? Because light attracts bugs!",
        "There are 10 types of people in the world: those who understand binary, and those who don't.",
        "A SQL query walks into a bar, walks up to two tables and asks: 'Can I join you?'",
        "Why did the developer go broke? Because he used up all his cache!",
    ]

    PYTHON_TIPS = [
        "Use 'enumerate(items)' instead of 'range(len(items))' when you need both index and value.",
        "Use 'pathlib.Path' instead of raw string paths for clean cross-platform file operations.",
        "List comprehensions like '[x*x for x in nums]' are faster and cleaner than manual append loops.",
        "Use 'dict.get(key, default)' to safely access dictionary keys without raising a KeyError.",
    ]

    MOTIVATION = [
        "Every great software engineer started by writing their first 'Hello, World!'. Keep shipping!",
        "Consistency beats intensity. Building 4 real Python projects already puts you ahead of the crowd!",
        "Debugging is just being the detective in a crime movie where you are also the murderer — keep going!",
    ]

    @classmethod
    def get_reply(cls, user_msg: str, user_name: str) -> str:
        clean = user_msg.strip()
        low = clean.lower()
        first_name = user_name.split()[0] if user_name.strip() else "Friend"

        # 1. Greetings
        if re.search(r"\b(hi|hello|hey|namaste|yo|hola)\b", low):
            return random.choice([
                f"Hey {first_name}! 👋 How can I help you today?",
                f"Hello {first_name}! Great to see you. Ask me anything or try a quick prompt below!",
                f"Hi {first_name}! Ready whenever you are — want a Python tip, a quick calculation, or a joke?",
            ])

        # 2. How are you / Wellbeing
        elif re.search(r"\b(how are you|how r u|kaise ho|kya haal)\b", low):
            return random.choice([
                "I'm running at 100% CPU efficiency and zero syntax errors! How are you doing today?",
                f"Doing awesome, {first_name}! Ready to help with your Python internship tasks.",
            ])

        # 3. Bot Identity
        elif re.search(r"\b(your name|who are you|what are you|tum kaun)\b", low):
            return (
                "I'm NovaBot Pro — a rule-based Python conversational assistant built for "
                "CodeAlpha Internship Task 4 using conditional logic, regex, and Tkinter!"
            )

        # 4. User Identity
        elif re.search(r"\b(my name|who am i|mera naam)\b", low):
            return f"You're signed in as {user_name}! You can update your profile photo or bio anytime in 'My Profile'."

        # 5. Live Time & Date
        elif re.search(r"\b(time|samay|clock)\b", low):
            now_time = datetime.now().strftime("%I:%M:%S %p")
            return f"The current system time is {now_time}."

        elif re.search(r"\b(date|today|day|tarikh)\b", low):
            today_str = datetime.now().strftime("%A, %d %B %Y")
            return f"Today is {today_str}."

        # 6. Safe Math Evaluator (e.g., "25 * 14", "calculate 100 / 4 + 5")
        elif re.search(r"^[\d\s\+\-\*\/\(\)\.\%]+$", low) or low.startswith(("calc ", "calculate ", "solve ")):
            expr = re.sub(r"^(calc|calculate|solve)\s+", "", low).strip()
            if re.fullmatch(r"[\d\s\+\-\*\/\(\)\.\%]+", expr) and any(op in expr for op in "+-*/%"):
                try:
                    result = eval(expr, {"__builtins__": None}, {})
                    if isinstance(result, float):
                        result = round(result, 4)
                    return f"Calculation Result:\n{expr} = {result}"
                except ZeroDivisionError:
                    return "Oops! Division by zero isn't allowed in math."
                except Exception:
                    return "That math expression looks incomplete. Try something like '24 * 15'."

        # 7. CodeAlpha Internship FAQ
        elif "codealpha" in low or "internship" in low or "certificate" in low:
            return (
                "CodeAlpha Python Internship Highlights:\n"
                "• Complete at least 2 or 3 tasks out of 4 to earn your QR-verified completion certificate.\n"
                "• Push projects to GitHub as 'CodeAlpha_ProjectName' and share a video demo on LinkedIn!"
            )

        # 8. Python Tip
        elif "python" in low or "tip" in low or "code" in low:
            return f"💡 Python Pro Tip:\n{random.choice(cls.PYTHON_TIPS)}"

        # 9. Programming Joke
        elif "joke" in low or "funny" in low or "laugh" in low:
            return f"😄 {random.choice(cls.JOKES)}"

        # 10. Motivation
        elif "motivat" in low or "inspire" in low or "quote" in low:
            return f"🚀 {random.choice(cls.MOTIVATION)}"

        # 11. Help / Capabilities
        elif "help" in low or "commands" in low or "what can you do" in low:
            return (
                "Here is what I can respond to:\n"
                "• Greetings: 'Hello', 'How are you?'\n"
                "• Time & Date: 'What is the time?', 'Today's date'\n"
                "• Quick Math: '24 * 15' or 'calculate 144 / 12'\n"
                "• Knowledge & Fun: 'CodeAlpha info', 'Python tip', 'Tell me a joke', 'Motivate me'\n"
                "• Farewell: 'Bye' or 'Exit'"
            )

        # 12. Gratitude
        elif re.search(r"\b(thanks|thank you|thx|shukriya)\b", low):
            return random.choice([
                f"You're very welcome, {first_name}! Let me know if you need anything else.",
                "Happy to help! Keep building awesome projects.",
            ])

        # 13. Farewell
        elif re.search(r"\b(bye|goodbye|see you|exit|quit)\b", low):
            return f"Goodbye {first_name}! 👋 Your chat history is saved automatically. Have a great day!"

        # 14. Graceful Fallback
        return (
            "I'm a rule-based assistant, so I didn't quite catch that phrasing.\n"
            "Try asking about 'time', 'date', 'Python tip', 'CodeAlpha info', 'joke', or type a math expression like '18 * 12'!"
        )


class NovaBotProApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("NovaBot Pro — Rule-Based Conversational Assistant")
        self.root.geometry("1040x700")
        self.root.minsize(960, 640)
        self.root.configure(bg="#F8FAFC")

        AVATAR_DIR.mkdir(exist_ok=True)
        self.users_db = self._load_users()
        self.current_user: str | None = None
        self.active_view = "chat"  # "chat" | "profile"
        self._image_refs: list = []

        self._show_auth_screen()

    # ── Persistence Layer ────────────────────────────────────────────────
    def _load_users(self) -> dict:
        if DATA_FILE.exists():
            try:
                return json.loads(DATA_FILE.read_text(encoding="utf-8"))
            except (json.JSONDecodeError, OSError):
                pass

        default_db = {
            "demo": {
                "password": hash_password("1234"),
                "full_name": "Alex Mercer",
                "email": "alex@novabot.io",
                "bio": "Python & AI Enthusiast",
                "avatar_path": "",
                "messages": [
                    {
                        "sender": "bot",
                        "text": "Welcome to NovaBot Pro, Alex! 👋 Type a message below or click any quick prompt chip to start chatting.",
                        "time": datetime.now().strftime("%I:%M %p"),
                    }
                ],
                "joined": datetime.now().strftime("%d %b %Y"),
            }
        }
        self._save_users(default_db)
        return default_db

    def _save_users(self, db: dict | None = None):
        target = db if db is not None else self.users_db
        DATA_FILE.write_text(json.dumps(target, indent=2), encoding="utf-8")

    @property
    def user_data(self) -> dict:
        return self.users_db[self.current_user]

    def _get_initials(self) -> str:
        parts = self.user_data["full_name"].split()
        if len(parts) >= 2:
            return (parts[0][0] + parts[1][0]).upper()
        return self.user_data["full_name"][:2].upper()

    # ── Circular Avatar Renderer (With EXIF Auto-Fix) ────────────────────
    def _create_avatar_widget(self, parent, size: int, bg_parent: str, clickable: bool = True):
        avatar_rel = self.user_data.get("avatar_path", "")
        avatar_file = (BASE_DIR / avatar_rel) if avatar_rel else None

        if PIL_AVAILABLE and avatar_file and avatar_file.is_file():
            try:
                with Image.open(avatar_file) as opened:
                    img = ImageOps.exif_transpose(opened).convert("RGBA")
                img = ImageOps.fit(img, (size, size), method=Image.Resampling.LANCZOS)

                mask_scale = 4
                big_mask = Image.new("L", (size * mask_scale, size * mask_scale), 0)
                draw = ImageDraw.Draw(big_mask)
                draw.ellipse((0, 0, size * mask_scale - 1, size * mask_scale - 1), fill=255)
                mask = big_mask.resize((size, size), resample=Image.Resampling.LANCZOS)

                circular = Image.new("RGBA", (size, size), (0, 0, 0, 0))
                circular.paste(img, (0, 0), mask=mask)

                ring_draw = ImageDraw.Draw(circular)
                ring_draw.ellipse((1, 1, size - 2, size - 2), outline="#4F46E5", width=2)

                photo = ImageTk.PhotoImage(circular)
                self._image_refs.append(photo)

                lbl = tk.Label(
                    parent,
                    image=photo,
                    bg=bg_parent,
                    bd=0,
                    cursor="hand2" if clickable else "arrow",
                )
                if clickable:
                    lbl.bind("<Button-1>", lambda _: self._switch_view("profile"))
                return lbl
            except Exception:
                pass

        canvas = tk.Canvas(
            parent,
            width=size,
            height=size,
            bg=bg_parent,
            highlightthickness=0,
            cursor="hand2" if clickable else "arrow",
        )
        canvas.create_oval(2, 2, size - 2, size - 2, fill="#4F46E5", outline="#4338CA", width=1)
        font_sz = max(9, int(size * 0.34))
        canvas.create_text(
            size // 2,
            size // 2,
            text=self._get_initials(),
            fill="#FFFFFF",
            font=("Segoe UI", font_sz, "bold"),
        )
        if clickable:
            canvas.bind("<Button-1>", lambda _: self._switch_view("profile"))
        return canvas

    def _clear_root(self):
        self._image_refs.clear()
        for widget in self.root.winfo_children():
            widget.destroy()

    # ═════════════════════════════════════════════════════════════════════
    # 1. MODERN SPLIT-SCREEN AUTH (LOGIN & SIGN UP)
    # ═════════════════════════════════════════════════════════════════════
    def _show_auth_screen(self, mode: str = "login"):
        self._clear_root()
        self.auth_mode = mode

        container = tk.Frame(self.root, bg="#F8FAFC")
        container.pack(fill="both", expand=True)
        container.columnconfigure(0, weight=5)
        container.columnconfigure(1, weight=6)
        container.rowconfigure(0, weight=1)

        # Left Brand Hero Panel
        left = tk.Frame(container, bg="#0F172A", padx=42, pady=48)
        left.grid(row=0, column=0, sticky="nsew")

        tk.Label(
            left, text="🤖 NovaBot Pro", font=("Segoe UI", 22, "bold"), bg="#0F172A", fg="#FFFFFF"
        ).pack(anchor="w")

        tk.Label(
            left,
            text="CONVERSATIONAL PYTHON ASSISTANT",
            font=("Segoe UI", 9, "bold"),
            bg="#0F172A",
            fg="#818CF8",
        ).pack(anchor="w", pady=(2, 28))

        tk.Label(
            left,
            text="Smart rule-based\nconversations in a\nclean desktop UI.",
            font=("Segoe UI", 24, "bold"),
            bg="#0F172A",
            fg="#F8FAFC",
            justify="left",
        ).pack(anchor="w", pady=(0, 18))

        tk.Label(
            left,
            text="Chat with a multi-intent Python bot supporting live time/date, math calculations, coding tips, persistent history, and custom user profiles.",
            font=("Segoe UI", 10),
            bg="#0F172A",
            fg="#94A3B8",
            wraplength=330,
            justify="left",
        ).pack(anchor="w", pady=(0, 32))

        features = [
            "✓  Multi-intent rule engine (if-elif-else + regex)",
            "✓  Instant math solver, time/date & Python tips",
            "✓  Personal user profile & circular photo avatar",
            "✓  Persistent chat history & .TXT export",
        ]
        for feat in features:
            tk.Label(
                left, text=feat, font=("Segoe UI", 10), bg="#0F172A", fg="#CBD5E1"
            ).pack(anchor="w", pady=4)

        tk.Label(
            left,
            text="Demo Login  →  Username: demo  |  Pass: 1234",
            font=("Consolas", 9),
            bg="#1E293B",
            fg="#818CF8",
            padx=12,
            pady=8,
        ).pack(side="bottom", anchor="w", fill="x")

        # Right Auth Card
        right = tk.Frame(container, bg="#F8FAFC")
        right.grid(row=0, column=1, sticky="nsew")

        card = tk.Frame(
            right, bg="#FFFFFF", highlightbackground="#E2E8F0", highlightthickness=1, padx=38, pady=34
        )
        card.place(relx=0.5, rely=0.5, anchor="center", width=410)

        heading = "Welcome back" if mode == "login" else "Create your account"
        sub = (
            "Sign in to resume your conversation with NovaBot."
            if mode == "login"
            else "Create an account to save your chats & profile."
        )

        tk.Label(card, text=heading, font=("Segoe UI", 18, "bold"), bg="#FFFFFF", fg="#0F172A").pack(anchor="w")
        tk.Label(card, text=sub, font=("Segoe UI", 10), bg="#FFFFFF", fg="#64748B").pack(
            anchor="w", pady=(2, 20)
        )

        self.auth_fullname_var = tk.StringVar()
        self.auth_email_var = tk.StringVar()
        self.auth_user_var = tk.StringVar(value="demo" if mode == "login" else "")
        self.auth_pass_var = tk.StringVar(value="1234" if mode == "login" else "")

        if mode == "signup":
            self._build_input(card, "Full Name", self.auth_fullname_var)
            self._build_input(card, "Email Address", self.auth_email_var)

        self._build_input(card, "Username", self.auth_user_var)

        tk.Label(card, text="Password", font=("Segoe UI", 9, "bold"), bg="#FFFFFF", fg="#334155").pack(
            anchor="w", pady=(6, 4)
        )
        pass_wrap = tk.Frame(card, bg="#FFFFFF", highlightbackground="#CBD5E1", highlightthickness=1)
        pass_wrap.pack(fill="x", pady=(0, 18))

        self.show_pass = False
        self.pass_entry = tk.Entry(
            pass_wrap,
            textvariable=self.auth_pass_var,
            show="•",
            font=("Segoe UI", 10),
            bg="#FFFFFF",
            fg="#0F172A",
            relief="flat",
        )
        self.pass_entry.pack(side="left", fill="x", expand=True, padx=10, pady=8)
        self.pass_entry.bind("<Return>", lambda _: self._handle_auth_submit())

        self.eye_btn = tk.Button(
            pass_wrap,
            text="Show",
            font=("Segoe UI", 8, "bold"),
            bg="#F1F5F9",
            fg="#475569",
            relief="flat",
            cursor="hand2",
            padx=8,
            command=self._toggle_password,
        )
        self.eye_btn.pack(side="right", padx=6, pady=4)

        btn_text = "Sign In  →" if mode == "login" else "Create Account  →"
        tk.Button(
            card,
            text=btn_text,
            font=("Segoe UI", 10, "bold"),
            bg="#4F46E5",
            fg="#FFFFFF",
            activebackground="#4338CA",
            activeforeground="#FFFFFF",
            relief="flat",
            cursor="hand2",
            pady=10,
            command=self._handle_auth_submit,
        ).pack(fill="x", pady=(0, 14))

        switch_row = tk.Frame(card, bg="#FFFFFF")
        switch_row.pack()
        prompt_txt = "New to NovaBot?" if mode == "login" else "Already have an account?"
        link_txt = "Create an account" if mode == "login" else "Sign in instead"
        next_mode = "signup" if mode == "login" else "login"

        tk.Label(switch_row, text=prompt_txt, font=("Segoe UI", 9), bg="#FFFFFF", fg="#64748B").pack(side="left")
        tk.Button(
            switch_row,
            text=link_txt,
            font=("Segoe UI", 9, "bold"),
            bg="#FFFFFF",
            fg="#4F46E5",
            activebackground="#FFFFFF",
            relief="flat",
            cursor="hand2",
            command=lambda: self._show_auth_screen(next_mode),
        ).pack(side="left", padx=(4, 0))

    def _build_input(self, parent, label: str, var: tk.StringVar):
        tk.Label(parent, text=label, font=("Segoe UI", 9, "bold"), bg="#FFFFFF", fg="#334155").pack(
            anchor="w", pady=(6, 4)
        )
        entry = tk.Entry(
            parent,
            textvariable=var,
            font=("Segoe UI", 10),
            bg="#FFFFFF",
            fg="#0F172A",
            relief="solid",
            bd=0,
            highlightthickness=1,
            highlightbackground="#CBD5E1",
            highlightcolor="#4F46E5",
        )
        entry.pack(fill="x", ipady=7, pady=(0, 6))

    def _toggle_password(self):
        self.show_pass = not self.show_pass
        self.pass_entry.config(show="" if self.show_pass else "•")
        self.eye_btn.config(text="Hide" if self.show_pass else "Show")

    def _handle_auth_submit(self):
        username = self.auth_user_var.get().strip().lower()
        password = self.auth_pass_var.get().strip()

        if not username or not password:
            messagebox.showwarning("Missing Fields", "Please enter both username and password.")
            return

        if self.auth_mode == "login":
            user = self.users_db.get(username)
            if not user or user["password"] != hash_password(password):
                messagebox.showerror("Login Failed", "Invalid username or password.")
                return
            self.current_user = username
            self.active_view = "chat"
            self._build_main_shell()
        else:
            full_name = self.auth_fullname_var.get().strip() or username.title()
            email = self.auth_email_var.get().strip() or f"{username}@novabot.io"
            if username in self.users_db:
                messagebox.showwarning("Username Taken", "That username already exists. Try another one.")
                return
            if len(password) < 4:
                messagebox.showwarning("Weak Password", "Password must be at least 4 characters.")
                return

            first = full_name.split()[0]
            self.users_db[username] = {
                "password": hash_password(password),
                "full_name": full_name,
                "email": email,
                "bio": "Python & AI Enthusiast",
                "avatar_path": "",
                "messages": [
                    {
                        "sender": "bot",
                        "text": f"Welcome to NovaBot Pro, {first}! 👋 Type a message below or click a quick chip to begin.",
                        "time": datetime.now().strftime("%I:%M %p"),
                    }
                ],
                "joined": datetime.now().strftime("%d %b %Y"),
            }
            self._save_users()
            self.current_user = username
            self.active_view = "chat"
            self._build_main_shell()

    # ═════════════════════════════════════════════════════════════════════
    # 2. MAIN APP SHELL (TOP NAVBAR + CHAT / PROFILE SWITCHER)
    # ═════════════════════════════════════════════════════════════════════
    def _build_main_shell(self):
        self._clear_root()

        navbar = tk.Frame(
            self.root, bg="#FFFFFF", height=66, highlightbackground="#E2E8F0", highlightthickness=1
        )
        navbar.pack(fill="x", side="top")
        navbar.pack_propagate(False)

        brand = tk.Frame(navbar, bg="#FFFFFF")
        brand.pack(side="left", padx=24)
        tk.Label(
            brand, text="🤖 NovaBot Pro", font=("Segoe UI", 15, "bold"), bg="#FFFFFF", fg="#0F172A"
        ).pack(side="left")

        # Navigation Pills
        nav_tabs = tk.Frame(navbar, bg="#F1F5F9", padx=4, pady=4)
        nav_tabs.pack(side="left", padx=28)

        chat_bg = "#FFFFFF" if self.active_view == "chat" else "#F1F5F9"
        chat_fg = "#0F172A" if self.active_view == "chat" else "#64748B"
        tk.Button(
            nav_tabs,
            text="Chat Studio",
            font=("Segoe UI", 9, "bold"),
            bg=chat_bg,
            fg=chat_fg,
            relief="flat",
            cursor="hand2",
            padx=14,
            pady=5,
            command=lambda: self._switch_view("chat"),
        ).pack(side="left")

        prof_bg = "#FFFFFF" if self.active_view == "profile" else "#F1F5F9"
        prof_fg = "#0F172A" if self.active_view == "profile" else "#64748B"
        tk.Button(
            nav_tabs,
            text="My Profile",
            font=("Segoe UI", 9, "bold"),
            bg=prof_bg,
            fg=prof_fg,
            relief="flat",
            cursor="hand2",
            padx=14,
            pady=5,
            command=lambda: self._switch_view("profile"),
        ).pack(side="left", padx=(4, 0))

        # Right Circular Avatar + Name + Logout
        right_controls = tk.Frame(navbar, bg="#FFFFFF")
        right_controls.pack(side="right", padx=24)

        avatar_widget = self._create_avatar_widget(right_controls, size=34, bg_parent="#FFFFFF", clickable=True)
        avatar_widget.pack(side="left")

        user_lbl = tk.Label(
            right_controls,
            text=f"  {self.user_data['full_name']}  ",
            font=("Segoe UI", 10, "bold"),
            bg="#FFFFFF",
            fg="#0F172A",
            cursor="hand2",
        )
        user_lbl.pack(side="left")
        user_lbl.bind("<Button-1>", lambda _: self._switch_view("profile"))

        tk.Button(
            right_controls,
            text="Logout",
            font=("Segoe UI", 9, "bold"),
            bg="#FEF2F2",
            fg="#DC2626",
            activebackground="#FEE2E2",
            activeforeground="#B91C1C",
            relief="flat",
            cursor="hand2",
            padx=12,
            pady=5,
            command=self._logout,
        ).pack(side="left", padx=(8, 0))

        self.body = tk.Frame(self.root, bg="#F8FAFC")
        self.body.pack(fill="both", expand=True, padx=24, pady=16)

        if self.active_view == "chat":
            self._render_chat_studio()
        else:
            self._render_profile()

    def _switch_view(self, view: str):
        self.active_view = view
        self._build_main_shell()

    def _logout(self):
        if messagebox.askyesno("Logout", f"Sign out of {self.user_data['full_name']}'s account?"):
            self.current_user = None
            self._show_auth_screen("login")

    # ═════════════════════════════════════════════════════════════════════
    # 3. MODERN CHAT STUDIO VIEW
    # ═════════════════════════════════════════════════════════════════════
    def _render_chat_studio(self):
        chat_card = tk.Frame(
            self.body, bg="#FFFFFF", highlightbackground="#E2E8F0", highlightthickness=1
        )
        chat_card.pack(fill="both", expand=True)

        # Top Bot Status Header
        bot_bar = tk.Frame(
            chat_card, bg="#FFFFFF", height=54, highlightbackground="#E2E8F0", highlightthickness=1
        )
        bot_bar.pack(fill="x", side="top")
        bot_bar.pack_propagate(False)

        left_info = tk.Frame(bot_bar, bg="#FFFFFF")
        left_info.pack(side="left", padx=18)

        tk.Label(
            left_info, text="NovaBot Assistant", font=("Segoe UI", 11, "bold"), bg="#FFFFFF", fg="#0F172A"
        ).pack(side="left")

        tk.Label(
            left_info,
            text="  ● Online (Rule-Based Engine)",
            font=("Segoe UI", 9, "bold"),
            bg="#FFFFFF",
            fg="#059669",
        ).pack(side="left", padx=(6, 0))

        right_actions = tk.Frame(bot_bar, bg="#FFFFFF")
        right_actions.pack(side="right", padx=16)

        tk.Button(
            right_actions,
            text="Clear Chat",
            font=("Segoe UI", 8, "bold"),
            bg="#F1F5F9",
            fg="#475569",
            relief="flat",
            cursor="hand2",
            padx=10,
            pady=4,
            command=self._clear_chat,
        ).pack(side="left", padx=(0, 8))

        tk.Button(
            right_actions,
            text="💾 Export Chat (.TXT)",
            font=("Segoe UI", 8, "bold"),
            bg="#0F172A",
            fg="#FFFFFF",
            relief="flat",
            cursor="hand2",
            padx=12,
            pady=4,
            command=self._export_chat,
        ).pack(side="left")

        # Scrollable Chat Feed Area
        feed_wrap = tk.Frame(chat_card, bg="#F8FAFC")
        feed_wrap.pack(fill="both", expand=True)

        self.chat_canvas = tk.Canvas(feed_wrap, bg="#F8FAFC", highlightthickness=0)
        scrollbar = tk.Scrollbar(feed_wrap, orient="vertical", command=self.chat_canvas.yview)
        self.messages_frame = tk.Frame(self.chat_canvas, bg="#F8FAFC")

        self.messages_frame.bind(
            "<Configure>",
            lambda _: self.chat_canvas.configure(scrollregion=self.chat_canvas.bbox("all")),
        )
        self.canvas_window = self.chat_canvas.create_window((0, 0), window=self.messages_frame, anchor="nw")
        self.chat_canvas.bind(
            "<Configure>", lambda e: self.chat_canvas.itemconfig(self.canvas_window, width=e.width)
        )
        self.chat_canvas.configure(yscrollcommand=scrollbar.set)

        self.chat_canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Mouse wheel scrolling
        self.chat_canvas.bind_all(
            "<MouseWheel>",
            lambda e: self.chat_canvas.yview_scroll(int(-1 * (e.delta / 120)), "units")
            if self.chat_canvas.winfo_exists()
            else None,
        )

        # Quick Prompt Suggestion Chips
        chips_bar = tk.Frame(chat_card, bg="#F8FAFC", padx=16, pady=6)
        chips_bar.pack(fill="x")

        quick_prompts = [
            "Hello!",
            "What is the time?",
            "Today's date",
            "24 * 15",
            "Python tip",
            "CodeAlpha info",
            "Tell me a joke",
            "Bye",
        ]
        for prompt in quick_prompts:
            tk.Button(
                chips_bar,
                text=prompt,
                font=("Segoe UI", 8, "bold"),
                bg="#EEF2FF",
                fg="#4338CA",
                activebackground="#E0E7FF",
                relief="flat",
                cursor="hand2",
                padx=10,
                pady=4,
                command=lambda p=prompt: self._send_message(p),
            ).pack(side="left", padx=(0, 6))

        # Bottom Message Composer Bar
        composer = tk.Frame(
            chat_card, bg="#FFFFFF", height=64, highlightbackground="#E2E8F0", highlightthickness=1
        )
        composer.pack(fill="x", side="bottom")
        composer.pack_propagate(False)

        self.msg_var = tk.StringVar()
        msg_entry = tk.Entry(
            composer,
            textvariable=self.msg_var,
            font=("Segoe UI", 10),
            bg="#F8FAFC",
            fg="#0F172A",
            relief="solid",
            bd=0,
            highlightthickness=1,
            highlightbackground="#CBD5E1",
            highlightcolor="#4F46E5",
        )
        msg_entry.pack(side="left", fill="x", expand=True, ipady=8, padx=(16, 10), pady=12)
        msg_entry.focus_set()
        msg_entry.bind("<Return>", lambda _: self._send_message())

        tk.Button(
            composer,
            text="Send  ➤",
            font=("Segoe UI", 10, "bold"),
            bg="#4F46E5",
            fg="#FFFFFF",
            activebackground="#4338CA",
            activeforeground="#FFFFFF",
            relief="flat",
            cursor="hand2",
            padx=20,
            pady=8,
            command=self._send_message,
        ).pack(side="right", padx=(0, 16), pady=12)

        # Render existing messages
        for msg in self.user_data["messages"]:
            self._append_bubble(msg["sender"], msg["text"], msg["time"])
        self._scroll_to_bottom()

    def _append_bubble(self, sender: str, text: str, time_str: str):
        row = tk.Frame(self.messages_frame, bg="#F8FAFC")
        row.pack(fill="x", padx=18, pady=6)

        if sender == "user":
            bubble = tk.Frame(row, bg="#4F46E5", padx=14, pady=9)
            bubble.pack(side="right", anchor="e")

            tk.Label(
                bubble,
                text=text,
                font=("Segoe UI", 10),
                bg="#4F46E5",
                fg="#FFFFFF",
                wraplength=520,
                justify="left",
            ).pack(anchor="w")

            tk.Label(
                bubble,
                text=f"You • {time_str}",
                font=("Segoe UI", 7),
                bg="#4F46E5",
                fg="#C7D2FE",
            ).pack(anchor="e", pady=(3, 0))
        else:
            bubble = tk.Frame(
                row,
                bg="#FFFFFF",
                highlightbackground="#E2E8F0",
                highlightthickness=1,
                padx=14,
                pady=9,
            )
            bubble.pack(side="left", anchor="w")

            tk.Label(
                bubble,
                text=text,
                font=("Segoe UI", 10),
                bg="#FFFFFF",
                fg="#0F172A",
                wraplength=540,
                justify="left",
            ).pack(anchor="w")

            tk.Label(
                bubble,
                text=f"🤖 NovaBot • {time_str}",
                font=("Segoe UI", 7),
                bg="#FFFFFF",
                fg="#64748B",
            ).pack(anchor="w", pady=(3, 0))

    def _scroll_to_bottom(self):
        self.chat_canvas.update_idletasks()
        self.chat_canvas.yview_moveto(1.0)

    def _send_message(self, override_text: str | None = None):
        raw = override_text if override_text is not None else self.msg_var.get()
        text = raw.strip()
        if not text:
            return

        if override_text is None:
            self.msg_var.set("")

        now_str = datetime.now().strftime("%I:%M %p")
        self.user_data["messages"].append({"sender": "user", "text": text, "time": now_str})
        self._append_bubble("user", text, now_str)

        reply = NovaBotEngine.get_reply(text, self.user_data["full_name"])
        bot_time = datetime.now().strftime("%I:%M %p")
        self.user_data["messages"].append({"sender": "bot", "text": reply, "time": bot_time})
        self._append_bubble("bot", reply, bot_time)

        self._save_users()
        self._scroll_to_bottom()

    def _clear_chat(self):
        if messagebox.askyesno("Clear Conversation", "Clear all chat messages for this account?"):
            first = self.user_data["full_name"].split()[0]
            self.user_data["messages"] = [
                {
                    "sender": "bot",
                    "text": f"Chat cleared, {first}! How can I help you next?",
                    "time": datetime.now().strftime("%I:%M %p"),
                }
            ]
            self._save_users()
            self._build_main_shell()

    def _export_chat(self):
        msgs = self.user_data["messages"]
        if not msgs:
            return

        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            initialfile=f"{self.current_user}_novabot_chat_{ts}.txt",
            filetypes=[("Text Files", "*.txt")],
        )
        if not path:
            return

        with open(path, "w", encoding="utf-8") as f:
            f.write("====================================================\n")
            f.write("          NOVABOT PRO — CHAT TRANSCRIPT             \n")
            f.write(f"  User     : {self.user_data['full_name']} (@{self.current_user})\n")
            f.write(f"  Exported : {datetime.now().strftime('%d %b %Y, %I:%M %p')}\n")
            f.write("====================================================\n\n")
            for m in msgs:
                who = self.user_data["full_name"] if m["sender"] == "user" else "NovaBot"
                f.write(f"[{m['time']}] {who}:\n{m['text']}\n\n")

        messagebox.showinfo("Transcript Saved", f"Chat transcript exported to:\n{path}")

    # ═════════════════════════════════════════════════════════════════════
    # 4. MODERN USER PROFILE & CIRCULAR PHOTO AVATAR VIEW
    # ═════════════════════════════════════════════════════════════════════
    def _render_profile(self):
        wrap = tk.Frame(self.body, bg="#F8FAFC")
        wrap.pack(fill="both", expand=True)
        wrap.columnconfigure(0, weight=2)
        wrap.columnconfigure(1, weight=3)
        wrap.rowconfigure(0, weight=1)

        id_card = tk.Frame(
            wrap, bg="#FFFFFF", highlightbackground="#E2E8F0", highlightthickness=1, padx=28, pady=22
        )
        id_card.grid(row=0, column=0, sticky="nsew", padx=(0, 12))

        avatar_big = self._create_avatar_widget(id_card, size=104, bg_parent="#FFFFFF", clickable=False)
        avatar_big.pack(pady=(4, 10))

        photo_btns = tk.Frame(id_card, bg="#FFFFFF")
        photo_btns.pack(pady=(0, 12))

        tk.Button(
            photo_btns,
            text="📷 Upload Photo",
            font=("Segoe UI", 8, "bold"),
            bg="#EEF2FF",
            fg="#4338CA",
            activebackground="#E0E7FF",
            relief="flat",
            cursor="hand2",
            padx=10,
            pady=4,
            command=self._upload_avatar,
        ).pack(side="left")

        if self.user_data.get("avatar_path"):
            tk.Button(
                photo_btns,
                text="↻ Rotate",
                font=("Segoe UI", 8, "bold"),
                bg="#F1F5F9",
                fg="#334155",
                activebackground="#E2E8F0",
                relief="flat",
                cursor="hand2",
                padx=8,
                pady=4,
                command=self._rotate_avatar,
            ).pack(side="left", padx=(6, 0))

            tk.Button(
                photo_btns,
                text="Remove",
                font=("Segoe UI", 8, "bold"),
                bg="#FEF2F2",
                fg="#DC2626",
                activebackground="#FEE2E2",
                relief="flat",
                cursor="hand2",
                padx=8,
                pady=4,
                command=self._remove_avatar,
            ).pack(side="left", padx=(6, 0))

        tk.Label(
            id_card,
            text=self.user_data["full_name"],
            font=("Segoe UI", 16, "bold"),
            bg="#FFFFFF",
            fg="#0F172A",
        ).pack()

        tk.Label(
            id_card,
            text=f"@{self.current_user}  •  {self.user_data['email']}",
            font=("Segoe UI", 9),
            bg="#FFFFFF",
            fg="#64748B",
        ).pack(pady=(2, 8))

        tk.Label(
            id_card,
            text=self.user_data["bio"],
            font=("Segoe UI", 9, "bold"),
            bg="#EEF2FF",
            fg="#4338CA",
            padx=12,
            pady=5,
        ).pack(pady=(0, 14))

        tk.Frame(id_card, bg="#E2E8F0", height=1).pack(fill="x", pady=8)

        total_msgs = len(self.user_data["messages"])
        user_sent = sum(1 for m in self.user_data["messages"] if m["sender"] == "user")
        stats = [
            ("Member Since", self.user_data["joined"]),
            ("Messages Sent", f"{user_sent} Prompts"),
            ("Total Chat History", f"{total_msgs} Messages"),
            ("Bot Engine", "Rule-Based NLP v1.0"),
        ]
        for lbl, val in stats:
            row = tk.Frame(id_card, bg="#FFFFFF")
            row.pack(fill="x", pady=4)
            tk.Label(row, text=lbl, font=("Segoe UI", 9), bg="#FFFFFF", fg="#64748B").pack(side="left")
            tk.Label(row, text=val, font=("Segoe UI", 9, "bold"), bg="#FFFFFF", fg="#0F172A").pack(
                side="right"
            )

        edit_card = tk.Frame(
            wrap, bg="#FFFFFF", highlightbackground="#E2E8F0", highlightthickness=1, padx=28, pady=24
        )
        edit_card.grid(row=0, column=1, sticky="nsew", padx=(12, 0))

        tk.Label(
            edit_card,
            text="Profile & Assistant Settings",
            font=("Segoe UI", 14, "bold"),
            bg="#FFFFFF",
            fg="#0F172A",
        ).pack(anchor="w", pady=(0, 14))

        self.prof_name_var = tk.StringVar(value=self.user_data["full_name"])
        self.prof_email_var = tk.StringVar(value=self.user_data["email"])
        self.prof_bio_var = tk.StringVar(value=self.user_data["bio"])

        self._build_input(edit_card, "Display Name (Bot uses this to greet you)", self.prof_name_var)
        self._build_input(edit_card, "Email Address", self.prof_email_var)
        self._build_input(edit_card, "Role / Bio Tag", self.prof_bio_var)

        tk.Button(
            edit_card,
            text="Save Profile Changes",
            font=("Segoe UI", 10, "bold"),
            bg="#0F172A",
            fg="#FFFFFF",
            relief="flat",
            cursor="hand2",
            pady=9,
            command=self._save_profile_updates,
        ).pack(fill="x", pady=(12, 20))

    def _upload_avatar(self):
        if not PIL_AVAILABLE:
            messagebox.showwarning(
                "Pillow Required",
                "Run 'pip install pillow' in your terminal to enable profile picture cropping.",
            )
            return

        file_path = filedialog.askopenfilename(
            title="Choose Profile Picture",
            filetypes=[("Image Files", "*.png *.jpg *.jpeg *.webp *.bmp")],
        )
        if not file_path:
            return

        try:
            with Image.open(file_path) as raw_img:
                src = ImageOps.exif_transpose(raw_img).convert("RGBA")

            src = ImageOps.fit(src, (256, 256), method=Image.Resampling.LANCZOS)
            dest_rel = f"avatars/{self.current_user}_avatar.png"
            src.save(BASE_DIR / dest_rel, format="PNG")

            self.user_data["avatar_path"] = dest_rel
            self._save_users()
            self._build_main_shell()
        except Exception as exc:
            messagebox.showerror("Upload Failed", f"Could not load image:\n{exc}")

    def _rotate_avatar(self):
        rel = self.user_data.get("avatar_path", "")
        if not (PIL_AVAILABLE and rel):
            return
        avatar_file = BASE_DIR / rel
        if not avatar_file.is_file():
            return
        try:
            with Image.open(avatar_file) as img:
                rotated = img.rotate(-90, expand=True)
            rotated.save(avatar_file, format="PNG")
            self._build_main_shell()
        except Exception as exc:
            messagebox.showerror("Rotate Failed", f"Could not rotate image:\n{exc}")

    def _remove_avatar(self):
        rel = self.user_data.get("avatar_path", "")
        if rel:
            old_file = BASE_DIR / rel
            if old_file.exists():
                try:
                    old_file.unlink()
                except OSError:
                    pass
        self.user_data["avatar_path"] = ""
        self._save_users()
        self._build_main_shell()

    def _save_profile_updates(self):
        self.user_data["full_name"] = self.prof_name_var.get().strip() or self.user_data["full_name"]
        self.user_data["email"] = self.prof_email_var.get().strip() or self.user_data["email"]
        self.user_data["bio"] = self.prof_bio_var.get().strip() or self.user_data["bio"]
        self._save_users()
        messagebox.showinfo("Profile Updated", "Your profile details have been saved.")
        self._build_main_shell()


if __name__ == "__main__":
    root = tk.Tk()
    NovaBotProApp(root)
    root.mainloop()