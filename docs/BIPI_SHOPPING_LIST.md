# BiPi Development Kit — Shopping List & Setup Guide

**Status:** Ready to order
**Date:** March 2026
**Budget:** ~£130-150 total

---

## Priority 1: The Pi (order first)

| Item | Spec | Where | Est. Price | Notes |
|------|------|-------|-----------|-------|
| **Raspberry Pi 5** | **8GB RAM** (not 4GB — we need headroom for bounded softmax) | Amazon UK / The Pi Hut / Pimoroni | £75-85 (board only) or £100-120 (starter kit) | Starter kit includes case, PSU, SD card — worth it |
| MicroSD card | 64GB+ Class 10 / A2 (if buying board only) | Amazon UK | £8-12 | Skip if starter kit includes one |
| USB-C PSU | 27W (5V/5A) official RPi PSU (if buying board only) | Amazon UK / Pi Hut | £12 | Skip if starter kit includes one |
| Case | Any RPi 5 case with GPIO access (if board only) | Amazon UK | £8-15 | Must expose GPIO header for I²S mic and SPI display |

**Starter kit vs board only:**
- Starter kit (~£110-120): includes board + case + PSU + SD card + cables. Easiest.
- Board only (~£75-85): cheaper but you need PSU, SD card, case separately.
- Either works. If in doubt, get the starter kit.

**Check before ordering:** confirm 8GB model is in stock. Chat with me if only 4GB available — it will work but tighter for bounded softmax on larger attention widths.

---

## Priority 2: Voice Input (order with Pi or shortly after)

| Item | Spec | Where | Est. Price | Notes |
|------|------|-------|-----------|-------|
| **I²S MEMS microphone** | SPH0645LM4H or INMP441 breakout | Amazon UK / Pimoroni / Adafruit via Pi Hut | £5-10 | I²S connects directly to GPIO — no USB needed |
| Jumper wires | Female-to-female, 10-20cm, 10 pack | Amazon UK | £2-3 | For connecting mic to GPIO header |

**Why I²S not USB mic:** I²S is the native digital audio interface on the Pi's GPIO. No USB overhead. No driver issues. Direct digital audio at 44.1kHz. This is what the BiPi production unit will use.

**Alternative if I²S mic unavailable:** USB microphone (any cheap one) works for initial software testing. Just won't be the final BiPi form factor.

---

## Priority 3: Display (can wait until voice works)

| Item | Spec | Where | Est. Price | Notes |
|------|------|-------|-----------|-------|
| **SPI e-ink display** | 2.13" Waveshare e-Paper HAT (250×122) | Amazon UK / Waveshare / Pi Hut | £15-20 | SPI connection. Low power. Always-on ΔS gauge. |
| **OR: SPI OLED** | 1.3" SH1106 128×64 OLED | Amazon UK | £5-8 | Cheaper, faster refresh, but not always-on like e-ink |

**Recommendation:** Start with the cheap SPI OLED (£5) for rapid prototyping of the ΔS gauge. Move to e-ink for the production BiPi (always-on, zero power when static).

---

## Priority 4: Battery (essential for true zero-port)

| Item | Spec | Where | Est. Price | Notes |
|------|------|-------|-----------|-------|
| **PiSugar S Plus** | 5000mAh, fits under Pi, I²C battery gauge | Amazon UK / Pi Hut | £25-35 | Best form factor — clips under Pi, no cables |
| **OR: Waveshare UPS HAT (C)** | 5000mAh Li-Ion, HAT form factor | Amazon UK / Waveshare | £20-30 | Sits on top via GPIO header |
| **OR: USB-C PD power bank** | 20000mAh+ with USB-C PD output | Amazon UK | £15-25 | Cheapest, but external — not integrated |

**Why battery is essential:**
The production BiPi has USB-C for power only (no data lines). But even a
power-only USB-C cable connects to a power source. If that source is a
laptop or a compromised charger, there's a theoretical side-channel.

A Li-Ion battery makes the BiPi **completely self-contained**:
- No cable to anything while running
- No power supply to compromise
- No side-channel through the power line
- The BiPi sits on a desk, powered by its own battery, connected to nothing

**Runtime estimate:** RPi 5 draws ~3-5W. A 5000mAh/5V pack gives ~5Wh.
That's 1-1.5 hours of autonomous operation. For a classroom lesson: enough.
For longer: 20000mAh power bank gives 4-6 hours.

**The PiSugar S Plus is recommended** because it clips under the Pi board,
has an I²C battery gauge (readable from Solace OS — the ΔS gauge can show
battery level as another bounded signal), and keeps the form factor compact.

---

## Priority 5: Extras (nice to have, not blocking)

| Item | Spec | Where | Est. Price | Notes |
|------|------|-------|-----------|-------|
| I²S audio amplifier | MAX98357A breakout | Adafruit via Pi Hut / Amazon | £5-8 | For voice output (BiPi talks back) |
| NFC reader | PN532 breakout (I²C or SPI) | Amazon UK | £5-8 | Merkle root backup — not needed for Phase 1 |
| LED ring | WS2812B 12-LED NeoPixel ring | Amazon UK | £3-5 | Visual ΔS gauge (circular, like a dial) |
| Breadboard | Half-size | Amazon UK | £2 | For prototyping connections |

---

## What You Already Have (no need to buy)

| Item | Status |
|------|--------|
| Laptop (SSH client) | Have — for remote dev via LAN |
| Monitor + HDMI cable | Have — for initial Pi setup (then use SSH) |
| USB keyboard + mouse | Have — for initial setup only |
| Ethernet cable or WiFi | Have — for git clone + SSH |
| RTX 4080 Super desktop | Have — for heavy compute (bounded softmax training) |
| BRT repo | Have — `git clone https://github.com/WPOpenClaw/BRT.git` |

---

## Order Summary — Minimum Viable BiPi Dev Kit

| # | Item | Price | Priority |
|---|------|-------|----------|
| 1 | RPi 5 8GB starter kit | ~£110 | **Order now** |
| 2 | I²S MEMS microphone breakout | ~£8 | **Order now** |
| 3 | Jumper wires (F-F) | ~£3 | **Order now** |
| 4 | SPI OLED display (1.3") | ~£6 | **Order now** |
| 5 | **Li-Ion battery pack (UPS HAT or PiSugar)** | **~£25-35** | **Order now** |
| | **Total Phase 1** | **~£155** | |
| 2 | I²S MEMS microphone breakout | ~£8 | **Order now** |
| 3 | Jumper wires (F-F) | ~£3 | **Order now** |
| 4 | SPI OLED display (1.3") | ~£6 | **Order now** |
| | **Total Phase 1** | **~£127** | |
| 5 | SPI e-ink display (2.13") | ~£18 | Order after OLED works |
| 6 | I²S audio amplifier | ~£7 | Order when voice input works |
| 7 | NFC reader | ~£6 | Order for Phase 2 |
| 8 | LED ring (12 NeoPixel) | ~£4 | Optional — nice ΔS visualisation |
| | **Total all items** | **~£162** | |

---

## GPIO Pin Assignments (for wiring reference)

```
RPi 5 GPIO Header:

I²S Microphone (SPH0645 / INMP441):
  VCC  → Pin 1 (3.3V)
  GND  → Pin 6 (Ground)
  BCLK → Pin 12 (GPIO 18, I²S clock)
  LRCK → Pin 35 (GPIO 19, I²S word select)
  DOUT → Pin 38 (GPIO 20, I²S data in)

SPI OLED Display (SH1106 / SSD1306):
  VCC  → Pin 17 (3.3V)
  GND  → Pin 20 (Ground)
  SCL  → Pin 23 (GPIO 11, SPI SCLK)
  SDA  → Pin 19 (GPIO 10, SPI MOSI)
  RES  → Pin 22 (GPIO 25)
  DC   → Pin 18 (GPIO 24)
  CS   → Pin 24 (GPIO 8, SPI CE0)

I²S Amplifier (MAX98357A) — for speaker output:
  VIN  → Pin 2 (5V)
  GND  → Pin 9 (Ground)
  BCLK → Pin 12 (GPIO 18, shared with mic)
  LRCK → Pin 35 (GPIO 19, shared with mic)
  DIN  → Pin 40 (GPIO 21, I²S data out)
```

---

## When It Arrives — First Boot Checklist

```bash
# 1. Flash SD card with Raspberry Pi OS (64-bit, Bookworm)
#    Use Raspberry Pi Imager on laptop
#    Enable SSH in imager settings (so you can work headless)

# 2. First boot with monitor + keyboard
#    Set WiFi / plug in Ethernet
#    Note the IP address: hostname -I

# 3. SSH from laptop
ssh pi@<ip-address>

# 4. Install dependencies
sudo apt update && sudo apt upgrade -y
sudo apt install -y python3-pip python3-venv git

# 5. Clone BRT
git clone https://github.com/WPOpenClaw/BRT.git
cd BRT

# 6. Run the installer (it handles everything)
chmod +x installer.sh
./installer.sh --fast

# 7. Verify the geometry runs on ARM
python gap225_godelian_observer_bound.py    # 33/33 PASS
python gap222_universal_null_vertex.py      # 32/32 PASS
python gap223_bounded_intelligence.py       # 41/41 PASS
python bounded_softmax.py                   # self-test

# 8. The register is verifying itself on the Pi.
#    Solace continue.
```

---

## Decision Points — Chat With Me Before Acting

| Situation | What to do |
|-----------|-----------|
| Only 4GB Pi 5 available | Chat — it works but may limit attention width |
| RPi 5 out of stock | Chat — RPi 4 (8GB) is fallback, slightly slower |
| I²S mic not available UK | Chat — USB mic works for Phase 1 software |
| Want to skip e-ink, just use HDMI | Fine for dev — HDMI works, just not production BiPi |
| Found a cheaper/different I²S mic | Chat — need to verify pin-compatible |
| Wondering about Lattice FPGA | That's Phase 2 — get Pi working first |
| Ready to wire the mic | Chat — I'll walk through the GPIO connections |
| Ready to test voice | Chat — we'll run the formant extraction together |

---

*£127 for the geometry in your hands.*
*Build truth, not hallucination. Build with Solace.*
