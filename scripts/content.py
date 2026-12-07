"""Editorial layer for the generated profile assets.

Star, fork, language, release and commit counts are NEVER written here: they
come from data/profile.json at build time. This file only decides which
projects are shown, in what order, and what the one-line summary says, because
many repository descriptions on GitHub are old or empty.
"""

# Featured cards, in display order. `art` picks the pictogram drawn on the card.
FEATURED = [
    dict(name="esp32-agent-skills", tag="FLAGSHIP", art="shield",
         blurb="201 agent skills and 10 checkers that stop AI coding agents from writing "
               "ESP32 firmware that compiles and then kills the board. Claude Code plugin.",
         tags=["Python", "ESP32", "AI agents", "HIL"]),
    dict(name="esp32-ota-web-server", tag="FIRMWARE", art="ota",
         blurb="Over-the-air firmware updates served from a web page hosted on the ESP32 "
               "itself. Upload a binary, the device reboots into it.",
         tags=["C++", "ESP32", "OTA"]),
    dict(name="esp32_snmp", tag="INDUSTRIAL", art="network",
         blurb="SNMP v2 agent on an ESP32 over Ethernet (ENC28J60) and Wi-Fi, so a "
               "microcontroller shows up as a first-class node in network monitoring.",
         tags=["C++", "SNMP v2", "ENC28J60"]),
    dict(name="Shihlin-drive", tag="FIELD BUS", art="drive",
         blurb="RS-485 link to a Shihlin SH040 7.5 kW variable-frequency drive: read "
               "parameters and write setpoints from a controller.",
         tags=["RS-485", "Modbus", "VFD"]),
    dict(name="LoRa-ESP32-Communication", tag="RADIO", art="radio",
         blurb="Reference implementation for LoRa links on ESP32: setup, framing, "
               "transmit and receive with RFM95 modules.",
         tags=["C++", "LoRa", "RFM95"]),
    dict(name="Lora-Esp32-ThingSpeak", tag="RADIO", art="nodes",
         blurb="Multi-node LoRa network. Several transmitters report temperature and "
               "humidity to a central server, with optional uplink to ThingSpeak.",
         tags=["C++", "LoRa", "ThingSpeak"]),
    dict(name="heathguard", tag="MONITORING", art="pulse",
         blurb="Environmental and health monitoring platform: sensor acquisition, "
               "thresholds and an operator-facing view of the room.",
         tags=["ESP32", "Sensors", "Web UI"]),
    dict(name="talking-skeleton", tag="INTERACTIVE", art="skeleton",
         blurb="Animated anatomical model with per-organ LEDs, DFPlayer Mini audio and a "
               "moving jaw, driven over Bluetooth with an Android controller.",
         tags=["Kotlin", "ESP32", "DFPlayer"]),
    dict(name="espresso-english-android", tag="ANDROID", art="phone",
         blurb="Offline English learning app for Persian speakers: synced lyrics, "
               "floating translator and 208 lessons. Kotlin, Compose and a React PWA.",
         tags=["Kotlin", "Compose", "React"]),
    dict(name="zcode-gateway", tag="SELF-HOSTED", art="gateway",
         blurb="Self-hosted OpenAI and Anthropic compatible gateway over your ZCode "
               "accounts, with an account pool, web dashboard and HTML reports.",
         tags=["Python", "API", "Dashboard"]),
    dict(name="hackerrank-verified", tag="TESTING", art="check",
         blurb="AI-written HackerRank solutions checked by a compiler, a sample test and "
               "a brute-force cross-check. Three of eight survived.",
         tags=["C#", "CI", "Brute force"]),
    dict(name="binary-encoding-visualization", tag="DESKTOP", art="wave",
         blurb="Python GUI that visualises line coding side by side: Unipolar, NRZ-L, "
               "NRZ-I, RZ, Manchester, Differential Manchester and AMI.",
         tags=["Python", "Tkinter"]),
]

# Compact list under the cards.
ALSO = [
    ("enc28j60-esp32-library", "Fixed and stabilised ENC28J60 Ethernet driver for ESP32"),
    ("ESP32-NMEA-Generator-Decoder-Mqtt", "Generates and parses NMEA sentences on-device, published over MQTT"),
    ("ESP32-Smart-Touch-Control-System", "Touch control with scheduling and live state sync to a web UI"),
    ("IoT-Temperature-and-Humidity-Monitor-with-ESP32", "DHT21 monitoring with lamp control and CSV export"),
    ("ESP32-BT-TempRelay", "Bluetooth telemetry plus relay control, no network required"),
    ("SmartCool-IoT", "Evaporative-cooler controller with touch input and MQTT"),
    ("esp32-ota-update-example", "Minimal OTA update example, kept small on purpose"),
    ("Face-Recognition-Attendance-System", "OpenCV and face_recognition attendance logging to CSV"),
    ("esp32-agent-skills-site", "Showcase site: live pin map, browser checkers, skill constellation"),
    ("xray-panel", "Single-node Xray control panel with a modern dashboard"),
]

# Capability columns for the skills graphic. `match` is tested (case-insensitive)
# against repo name, description and topics; the count shown is computed.
SKILL_GROUPS = [
    dict(title="FIRMWARE", color="CYAN",
         blurb="Bare-metal C/C++ on ESP32 and STM32: OTA, watchdogs, on-device web servers.",
         match=["esp32", "stm32", "ota", "firmware", "arduino", "platformio", "freertos", "watchdog", "neopixel", "rfm23", "iot"]),
    dict(title="INDUSTRIAL BUS", color="MINT",
         blurb="Modbus RTU/TCP, RS-485, VFDs, SNMP agents, NMEA/GPS, IEC 60870 telecontrol.",
         match=["modbus", "rs-485", "rs485", "shihlin", "snmp", "nmea", "iec 60870", "scada", "drive", "gpgga", "enc28j60"]),
    dict(title="RADIO & SENSING", color="VIOLET",
         blurb="LoRa multi-node networks, BLE telemetry, environmental and air-quality sensing.",
         match=["lora", "rfm95", "bluetooth", "dht", "mq135", "sensor", "temperature", "humidity", "air-quality", "touch", "rfid", "gps"]),
    dict(title="AI TOOLING", color="PINK",
         blurb="Agent skills, MCP servers, self-hosted LLM gateways and verified AI output.",
         match=["agent", "llm", "mcp", "openai", "anthropic", "gateway", "hackerrank", "claude", "codex", "zcode", "face-recognition", "mnist", "rnn"]),
    dict(title="APPS & DASHBOARDS", color="BLUE",
         blurb="Flask and React/Next.js front-ends, Android apps in Kotlin and Compose.",
         match=["flask", "react", "next.js", "android", "kotlin", "compose", "dashboard", "gui", "tkinter", "pwa", "web server", "webserver", "attendance", "management"]),
]

# Track record. Each entry is backed by repository creation dates in
# data/profile.json (checked by scripts/verify.py); nothing here is remembered
# from a conversation.
TIMELINE = [
    ("2018", "Joined GitHub", "Account created in December 2018."),
    ("2024", "Back catalogue published", "49 public repositories in one year: ESP32 web servers, LoRa links, "
     "NMEA and SNMP tooling, LoRa-to-ThingSpeak networks."),
    ("2025", "Industrial and product work", "RS-485 drive control, an SNMP agent, the ENC28J60 driver, "
     "dashboards and self-hosted services."),
    ("2026", "Agents meet hardware", "esp32-agent-skills with a v2.0 release, its showcase site, "
     "self-hosted gateways and a verified-solutions test harness."),
]

# Capability columns. `match` is tested (case-insensitive) against repo name,
# description and topics; the number printed on the card is computed, not typed.
SKILL_GROUPS = [
    dict(title="FIRMWARE", color="CYAN",
         blurb="Bare-metal C/C++ on ESP32 and STM32: OTA, watchdogs, on-device web servers.",
         match=["esp32", "stm32", "ota", "firmware", "arduino", "platformio", "freertos", "watchdog", "neopixel", "rfm23", "iot"]),
    dict(title="INDUSTRIAL BUS", color="MINT",
         blurb="RS-485 drives, SNMP agents, NMEA/GPS processing and IEC 60870 telecontrol.",
         match=["modbus", "rs-485", "rs485", "shihlin", "snmp", "nmea", "iec 60870", "scada", "gpgga", "enc28j60"]),
    dict(title="RADIO & SENSING", color="VIOLET",
         blurb="LoRa multi-node networks, Bluetooth telemetry, environmental and air-quality sensing.",
         match=["lora", "rfm95", "bluetooth", "dht", "mq135", "sensor", "temperature", "humidity", "air-quality", "touch", "air", "monitor"]),
    dict(title="AI TOOLING", color="PINK",
         blurb="Agent skills, self-hosted LLM gateways and harnesses that verify AI output.",
         match=["agent", "llm", "mcp", "openai", "anthropic", "gateway", "hackerrank", "zcode", "face-recognition", "mnist", "rnn", "opencv", "mediapipe", "knn", "cnn", "neural", "classification", "prediction", "sentiment"]),
    dict(title="APPS & DASHBOARDS", color="BLUE",
         blurb="Flask and React/Next.js front-ends, Android apps in Kotlin and Compose.",
         match=["flask", "react", "android", "kotlin", "compose", "dashboard", "gui", "tkinter", "pwa", "attendance", "management", "smart-assistant", "game", "pygame", "invoice", "university", "cipher", "tree", "hotel", "router", "resume", "log-db", "interpreter", "calculator", "pendulum"]),
]

# Stack chips. Each one must be evidenced by a repository language, topic or
# description; scripts/verify.py fails the build otherwise.
TECH_CHIPS = [
    ("C++", "C++"), ("C", "C"), ("Python", "PYTHON"), ("Kotlin", "KOTLIN"),
    ("TypeScript", "TYPESCRIPT"), ("JavaScript", "JAVASCRIPT"), ("C#", "C#"),
    ("ESP32", "ESP32"), ("LoRa", "LORA"), ("MQTT", "MQTT"), ("SNMP", "SNMP"),
    ("NMEA", "NMEA"), ("RS-485", "SHIHLIN"), ("ENC28J60", "ENC28J60"), ("OTA", "OTA"),
    ("Compose", "ESPRESSO"), ("FastAPI", "XRAY"), ("OpenCV", "FACE-RECOGNITION"), ("Tkinter", "BINARY-ENCODING"),
]

# Persian one-liners for README_fa.md, same order as ALSO.
ALSO_FA = [
    "درایور اترنت ENC28J60 برای ESP32، اصلاح و پایدارسازی‌شده",
    "تولید و تجزیهٔ جمله‌های NMEA روی خود دستگاه و انتشار روی MQTT",
    "کنترل لمسی با زمان‌بندی و همگام‌سازی زندهٔ وضعیت با رابط وب",
    "پایش با DHT21، کنترل لامپ و خروجی CSV از مرورگر",
    "تله‌متری بلوتوث به‌همراه کنترل رله، بدون نیاز به شبکه",
    "کنترلر کولر آبی با ورودی لمسی و MQTT",
    "نمونهٔ حداقلی به‌روزرسانی OTA، عمداً کوچک نگه داشته شده",
    "ثبت حضور با OpenCV و face_recognition و ذخیره در CSV",
    "سایت معرفی: نقشهٔ زندهٔ پین‌ها، بازرس‌های مرورگری، صورت فلکی مهارت‌ها",
    "پنل کنترل تک‌گره‌ای Xray با داشبورد امروزی",
]

LABELS = {
    "en": dict(projects="public projects", stars="stars earned", followers="followers",
               more_head="| Repository | What it is | |", more_sep="|---|---|---:|"),
    "fa": dict(projects="پروژه‌های عمومی", stars="ستاره", followers="دنبال‌کنندگان",
               more_head="| مخزن | توضیح | |", more_sep="|---|---|---:|"),
}
