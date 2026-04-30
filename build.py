#!/usr/bin/env python3
"""Assemble complete Evoessence website from section files."""
import os

DIR = os.path.dirname(os.path.abspath(__file__))

def read_section(name):
    path = os.path.join(DIR, f"section-{name}.html")
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

campanhas = read_section("campanhas")
eventos = read_section("eventos")
embaixadores = read_section("embaixadores")
investimentos = read_section("investimentos")

html = f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Evoessence — Planejamento Anual 2026/2027</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;0,600;0,700;1,300;1,400&family=Lora:ital,wght@0,400;0,500;0,600;0,700;1,400&family=Playfair+Display:ital,wght@0,400;0,500;0,600;0,700;0,800;0,900;1,400&display=swap" rel="stylesheet">
  <style>
    /* ============================
       RESET & BASE
    ============================ */
    *, *::before, *::after {{ box-sizing: border-box; margin: 0; padding: 0; }}

    :root {{
      --bg-cream: #FAF6F1;
      --bg-warm: #F0E8DE;
      --brown-dark: #4A2C17;
      --brown-medium: #6B3F20;
      --brown-light: #8B5E3C;
      --gold: #C9A84C;
      --gold-light: #D4B96A;
      --gold-dark: #A68B3A;
      --text-dark: #2D1810;
      --text-body: #3E2A1C;
      --text-muted: #7A6555;
      --border-light: #E8DDD0;
      --white: #FFFFFF;
      --shadow-sm: 0 2px 8px rgba(74,44,23,0.06);
      --shadow-md: 0 4px 16px rgba(74,44,23,0.1);
      --shadow-lg: 0 8px 32px rgba(74,44,23,0.14);
      --radius-sm: 6px;
      --radius-md: 12px;
      --radius-lg: 20px;
      --transition: 0.3s ease;
    }}

    html {{ scroll-behavior: smooth; scroll-padding-top: 80px; }}
    body {{
      font-family: 'Lora', 'Georgia', serif;
      background: var(--bg-cream);
      color: var(--text-body);
      line-height: 1.75;
      font-size: 16px;
      -webkit-font-smoothing: antialiased;
    }}

    /* ============================
       ARABESQUE PATTERN (SVG BG)
    ============================ */
    .arabesque-divider {{
      width: 100%;
      height: 40px;
      background-image: url("data:image/svg+xml,%3Csvg width='60' height='40' viewBox='0 0 60 40' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath d='M30 0 Q45 20 30 40 Q15 20 30 0z' fill='none' stroke='%23C9A84C' stroke-width='0.5' opacity='0.3'/%3E%3Cpath d='M0 20 Q15 0 30 20 Q15 40 0 20z' fill='none' stroke='%23C9A84C' stroke-width='0.5' opacity='0.3'/%3E%3Cpath d='M60 20 Q45 0 30 20 Q45 40 60 20z' fill='none' stroke='%23C9A84C' stroke-width='0.5' opacity='0.3'/%3E%3C/svg%3E");
      background-repeat: repeat-x;
      background-position: center;
      opacity: 0.6;
    }}

    /* ============================
       NAVIGATION
    ============================ */
    .main-nav {{
      position: fixed;
      top: 0;
      left: 0;
      right: 0;
      z-index: 1000;
      background: rgba(250,246,241,0.95);
      backdrop-filter: blur(12px);
      -webkit-backdrop-filter: blur(12px);
      border-bottom: 1px solid var(--border-light);
      transition: var(--transition);
    }}
    .main-nav.scrolled {{
      box-shadow: var(--shadow-sm);
    }}
    .nav-inner {{
      max-width: 1200px;
      margin: 0 auto;
      padding: 0 2rem;
      display: flex;
      align-items: center;
      justify-content: space-between;
      height: 70px;
    }}
    .nav-brand {{
      font-family: 'Playfair Display', serif;
      font-size: 1.4rem;
      font-weight: 600;
      color: var(--brown-dark);
      letter-spacing: 0.08em;
      text-decoration: none;
    }}
    .nav-links {{
      display: flex;
      gap: 0.5rem;
      list-style: none;
    }}
    .nav-links a {{
      text-decoration: none;
      color: var(--text-muted);
      font-family: 'Cormorant Garamond', serif;
      font-size: 0.95rem;
      font-weight: 500;
      letter-spacing: 0.04em;
      padding: 0.5rem 1rem;
      border-radius: var(--radius-sm);
      transition: var(--transition);
      position: relative;
    }}
    .nav-links a:hover,
    .nav-links a.active {{
      color: var(--brown-dark);
      background: rgba(201,168,76,0.08);
    }}
    .nav-links a.active::after {{
      content: '';
      position: absolute;
      bottom: 4px;
      left: 50%;
      transform: translateX(-50%);
      width: 20px;
      height: 2px;
      background: var(--gold);
      border-radius: 1px;
    }}

    /* Mobile nav toggle */
    .nav-toggle {{
      display: none;
      background: none;
      border: none;
      cursor: pointer;
      padding: 0.5rem;
    }}
    .nav-toggle span {{
      display: block;
      width: 24px;
      height: 2px;
      background: var(--brown-dark);
      margin: 5px 0;
      transition: var(--transition);
    }}

    @media (max-width: 768px) {{
      .nav-toggle {{ display: block; }}
      .nav-links {{
        position: fixed;
        top: 70px;
        left: 0;
        right: 0;
        background: rgba(250,246,241,0.98);
        backdrop-filter: blur(12px);
        flex-direction: column;
        padding: 1rem;
        border-bottom: 1px solid var(--border-light);
        transform: translateY(-120%);
        transition: transform 0.3s ease, visibility 0s 0.3s, opacity 0.3s ease;
        box-shadow: var(--shadow-md);
        visibility: hidden;
        opacity: 0;
      }}
      .nav-links.open {{
        transform: translateY(0);
        visibility: visible;
        opacity: 1;
        transition: transform 0.3s ease, visibility 0s 0s, opacity 0.3s ease;
      }}
      .nav-links a {{
        padding: 0.75rem 1rem;
        font-size: 1.05rem;
      }}
    }}

    /* ============================
       HERO SECTION
    ============================ */
    .hero {{
      min-height: 100vh;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      text-align: center;
      padding: 2rem;
      background: linear-gradient(170deg, var(--bg-cream) 0%, var(--bg-warm) 50%, #E8D5C0 100%);
      position: relative;
      overflow: hidden;
    }}
    .hero::before {{
      content: '';
      position: absolute;
      top: -50%;
      left: -50%;
      width: 200%;
      height: 200%;
      background-image: url("data:image/svg+xml,%3Csvg width='80' height='80' viewBox='0 0 80 80' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath d='M40 0 Q60 20 40 40 Q20 20 40 0z' fill='none' stroke='%23C9A84C' stroke-width='0.3' opacity='0.12'/%3E%3Cpath d='M0 40 Q20 20 40 40 Q20 60 0 40z' fill='none' stroke='%23C9A84C' stroke-width='0.3' opacity='0.12'/%3E%3Cpath d='M80 40 Q60 20 40 40 Q60 60 80 40z' fill='none' stroke='%23C9A84C' stroke-width='0.3' opacity='0.12'/%3E%3Cpath d='M40 80 Q60 60 40 40 Q20 60 40 80z' fill='none' stroke='%23C9A84C' stroke-width='0.3' opacity='0.12'/%3E%3C/svg%3E");
      background-repeat: repeat;
      animation: patternDrift 60s linear infinite;
    }}
    @keyframes patternDrift {{
      0% {{ transform: translate(0,0) rotate(0deg); }}
      100% {{ transform: translate(40px,40px) rotate(3deg); }}
    }}
    .hero-content {{
      position: relative;
      z-index: 1;
      max-width: 700px;
    }}
    .hero-logo {{
      font-family: 'Playfair Display', serif;
      font-size: clamp(2.5rem, 6vw, 4.5rem);
      font-weight: 700;
      color: var(--brown-dark);
      letter-spacing: 0.15em;
      text-transform: uppercase;
      margin-bottom: 0.5rem;
      line-height: 1.1;
    }}
    .hero-tagline {{
      font-family: 'Cormorant Garamond', serif;
      font-size: clamp(1.1rem, 2.5vw, 1.5rem);
      color: var(--text-muted);
      font-weight: 300;
      font-style: italic;
      letter-spacing: 0.06em;
      margin-bottom: 2rem;
    }}
    .hero-divider {{
      width: 60px;
      height: 2px;
      background: linear-gradient(90deg, transparent, var(--gold), transparent);
      margin: 0 auto 2rem;
    }}
    .hero-subtitle {{
      font-family: 'Cormorant Garamond', serif;
      font-size: clamp(1.3rem, 3vw, 1.8rem);
      color: var(--brown-dark);
      font-weight: 500;
      margin-bottom: 0.75rem;
    }}
    .hero-period {{
      font-family: 'Lora', serif;
      font-size: 1rem;
      color: var(--text-muted);
      letter-spacing: 0.12em;
      text-transform: uppercase;
      margin-bottom: 3rem;
    }}
    .hero-scroll {{
      display: inline-flex;
      align-items: center;
      gap: 0.5rem;
      color: var(--gold);
      font-family: 'Cormorant Garamond', serif;
      font-size: 0.95rem;
      letter-spacing: 0.1em;
      text-transform: uppercase;
      text-decoration: none;
      animation: scrollPulse 2s ease-in-out infinite;
    }}
    .hero-scroll svg {{
      width: 16px;
      height: 16px;
      stroke: var(--gold);
    }}
    @keyframes scrollPulse {{
      0%, 100% {{ opacity: 0.6; transform: translateY(0); }}
      50% {{ opacity: 1; transform: translateY(4px); }}
    }}

    /* ============================
       CONTENT SECTIONS (SHARED)
    ============================ */
    .content-section {{
      max-width: 1200px;
      margin: 0 auto;
      padding: 5rem 2rem;
      display: none;
    }}
    .content-section.active {{
      display: block;
      animation: sectionFadeIn 0.5s ease;
    }}
    @keyframes sectionFadeIn {{
      from {{ opacity: 0; transform: translateY(16px); }}
      to {{ opacity: 1; transform: translateY(0); }}
    }}

    .section-header {{
      text-align: center;
      margin-bottom: 3rem;
    }}
    .section-label {{
      display: inline-block;
      font-family: 'Cormorant Garamond', serif;
      font-size: 0.85rem;
      letter-spacing: 0.15em;
      text-transform: uppercase;
      color: var(--gold);
      margin-bottom: 0.5rem;
    }}
    .section-header h2,
    .section-intro h2 {{
      font-family: 'Playfair Display', serif;
      font-size: clamp(1.8rem, 4vw, 2.5rem);
      font-weight: 600;
      color: var(--brown-dark);
      margin-bottom: 0.5rem;
    }}
    .section-header .section-subtitle {{
      font-family: 'Cormorant Garamond', serif;
      font-size: 1.1rem;
      color: var(--text-muted);
      font-style: italic;
    }}
    .section-header .section-description {{
      font-family: 'Cormorant Garamond', serif;
      font-size: 1.1rem;
      color: var(--text-muted);
      font-style: italic;
    }}
    .section-title {{
      font-family: 'Playfair Display', serif;
      font-size: clamp(1.8rem, 4vw, 2.5rem);
      font-weight: 600;
      color: var(--brown-dark);
    }}

    /* Section intro */
    .section-intro {{
      text-align: center;
      margin-bottom: 3rem;
    }}
    .section-intro h3 {{
      font-family: 'Playfair Display', serif;
      font-size: 1.3rem;
      color: var(--brown-dark);
      font-weight: 500;
      margin-top: 1rem;
    }}
    .section-intro .period,
    .section-intro .tagline {{
      font-family: 'Cormorant Garamond', serif;
      font-size: 1.05rem;
      color: var(--text-muted);
      font-style: italic;
    }}

    /* Content blocks */
    .content-block {{
      margin-bottom: 2.5rem;
    }}
    .content-block h3 {{
      font-family: 'Playfair Display', serif;
      font-size: 1.3rem;
      color: var(--brown-dark);
      margin-bottom: 1rem;
      padding-bottom: 0.5rem;
      border-bottom: 1px solid var(--border-light);
    }}
    .content-block h4 {{
      font-family: 'Cormorant Garamond', serif;
      font-size: 1.15rem;
      font-weight: 600;
      color: var(--brown-medium);
      margin-bottom: 0.75rem;
      margin-top: 1.5rem;
      letter-spacing: 0.04em;
      text-transform: uppercase;
    }}
    .content-block p {{
      margin-bottom: 0.75rem;
    }}
    .content-block ul,
    .content-block ol {{
      margin: 0.75rem 0 0.75rem 1.5rem;
    }}
    .content-block li {{
      margin-bottom: 0.4rem;
    }}

    /* Strategy box */
    .strategy-box {{
      background: linear-gradient(135deg, rgba(201,168,76,0.06), rgba(201,168,76,0.02));
      border-left: 3px solid var(--gold);
      padding: 1.25rem 1.5rem;
      margin: 1.25rem 0;
      border-radius: 0 var(--radius-sm) var(--radius-sm) 0;
      font-size: 0.95rem;
    }}
    .strategy-box p {{
      margin-bottom: 0.5rem;
    }}
    .strategy-box p:last-child {{
      margin-bottom: 0;
    }}
    .strategy-box blockquote {{
      font-style: italic;
      color: var(--brown-medium);
      border: none;
      padding: 0;
      margin: 0;
    }}

    /* ============================
       CAMPANHAS — ACCORDION
    ============================ */
    .months-accordion {{
      display: flex;
      flex-direction: column;
      gap: 0.75rem;
    }}
    .month-card {{
      background: var(--white);
      border-radius: var(--radius-md);
      overflow: hidden;
      box-shadow: var(--shadow-sm);
      border: 1px solid var(--border-light);
      transition: var(--transition);
    }}
    .month-card:hover {{
      box-shadow: var(--shadow-md);
    }}
    .month-header {{
      width: 100%;
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 1.25rem 1.5rem;
      background: var(--white);
      border: none;
      cursor: pointer;
      font-family: inherit;
      text-align: left;
      transition: background var(--transition);
    }}
    .month-header:hover {{
      background: rgba(240,232,222,0.3);
    }}
    .month-header-left {{
      display: flex;
      flex-direction: column;
      gap: 0.2rem;
    }}
    .month-name {{
      font-family: 'Playfair Display', serif;
      font-size: 1.15rem;
      font-weight: 600;
      color: var(--brown-dark);
    }}
    .month-subtitle {{
      font-family: 'Cormorant Garamond', serif;
      font-size: 0.95rem;
      color: var(--text-muted);
      font-style: italic;
    }}
    .month-toggle {{
      font-size: 1.5rem;
      color: var(--gold);
      font-weight: 300;
      transition: transform var(--transition);
      width: 30px;
      height: 30px;
      display: flex;
      align-items: center;
      justify-content: center;
      border-radius: 50%;
      background: rgba(201,168,76,0.08);
    }}
    .month-card.open .month-toggle {{
      transform: rotate(45deg);
    }}
    .month-content {{
      max-height: 0;
      overflow: hidden;
      transition: max-height 0.5s ease;
      padding: 0 1.5rem;
    }}
    .month-card.open .month-content {{
      max-height: 5000px;
      padding: 0 1.5rem 1.5rem;
    }}

    /* Date cards */
    .date-card {{
      background: rgba(240,232,222,0.3);
      border-radius: var(--radius-sm);
      padding: 1.25rem;
      margin: 1rem 0;
      border: 1px solid var(--border-light);
    }}
    .date-card h5 {{
      font-family: 'Playfair Display', serif;
      font-size: 1.05rem;
      color: var(--brown-dark);
      margin-bottom: 0.5rem;
    }}
    .date-card .concept {{
      color: var(--gold-dark);
      font-size: 0.95rem;
      margin-bottom: 0.75rem;
    }}

    /* Reference links (YouTube etc.) */
    .reference-link {{
      display: flex;
      align-items: center;
      gap: 0.5rem;
      background: rgba(255,255,255,0.7);
      border: 1px solid var(--border-light);
      border-radius: var(--radius-sm);
      padding: 0.6rem 0.85rem;
      margin: 0.5rem 0;
      font-size: 0.88rem;
      flex-wrap: wrap;
    }}
    .reference-link .ref-arrow {{
      color: var(--gold);
      font-size: 1rem;
      flex-shrink: 0;
    }}
    .reference-link .ref-label {{
      font-family: 'Cormorant Garamond', serif;
      font-weight: 700;
      color: var(--brown-dark);
      text-transform: uppercase;
      letter-spacing: 0.05em;
      font-size: 0.78rem;
      flex-shrink: 0;
    }}
    .reference-link a {{
      color: var(--brown-medium);
      text-decoration: none;
      word-break: break-all;
      transition: color var(--transition);
      border-bottom: 1px solid var(--gold-light);
      padding-bottom: 1px;
    }}
    .reference-link a:hover {{
      color: var(--gold-dark);
      border-bottom-color: var(--gold-dark);
    }}

    /* Campaign highlight */
    .campaign-highlight {{
      background: linear-gradient(135deg, rgba(74,44,23,0.03), rgba(201,168,76,0.06));
      border: 1px solid var(--gold-light);
      border-radius: var(--radius-md);
      padding: 1.5rem;
      margin: 1.5rem 0;
    }}
    .campaign-highlight h5 {{
      font-family: 'Playfair Display', serif;
      font-size: 1.1rem;
      color: var(--brown-dark);
      margin-bottom: 0.75rem;
    }}

    /* Editorial lines */
    .editorial-lines {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
      gap: 0.75rem;
      margin: 1rem 0;
    }}
    .editorial-lines li {{
      list-style: none;
      background: var(--white);
      padding: 0.75rem 1rem;
      border-radius: var(--radius-sm);
      border-left: 2px solid var(--gold);
      font-size: 0.92rem;
    }}

    /* Objectives */
    .objectives-box {{
      background: rgba(74,44,23,0.03);
      border-radius: var(--radius-sm);
      padding: 1.25rem;
      margin-top: 1rem;
    }}
    .objectives-box h5 {{
      font-family: 'Cormorant Garamond', serif;
      font-weight: 600;
      color: var(--brown-dark);
      margin-bottom: 0.5rem;
      text-transform: uppercase;
      font-size: 0.9rem;
      letter-spacing: 0.06em;
    }}
    .objectives-list {{
      list-style: none;
      padding: 0;
      margin: 0;
    }}
    .objectives-list li {{
      padding: 0.4rem 0;
      padding-left: 1.25rem;
      position: relative;
      font-size: 0.92rem;
    }}
    .objectives-list li::before {{
      content: '\\25C6';
      position: absolute;
      left: 0;
      color: var(--gold);
      font-size: 0.6rem;
      top: 0.55rem;
    }}

    /* ============================
       EVENTOS — CARDS
    ============================ */
    .section-part {{
      margin-bottom: 3rem;
    }}
    .section-part > h3 {{
      font-family: 'Playfair Display', serif;
      font-size: 1.4rem;
      color: var(--brown-dark);
      margin-bottom: 1.5rem;
      padding-bottom: 0.5rem;
      border-bottom: 2px solid var(--gold);
    }}
    .section-part > h4 {{
      font-family: 'Cormorant Garamond', serif;
      font-size: 1.15rem;
      font-weight: 600;
      color: var(--brown-medium);
      margin-bottom: 0.75rem;
      margin-top: 1.5rem;
      text-transform: uppercase;
      letter-spacing: 0.04em;
    }}
    .section-part > p {{
      margin-bottom: 0.75rem;
    }}
    .section-part ul {{
      margin: 0.75rem 0 0.75rem 1.5rem;
    }}
    .section-part li {{
      margin-bottom: 0.4rem;
    }}

    .event-card {{
      background: var(--white);
      border-radius: var(--radius-md);
      overflow: hidden;
      box-shadow: var(--shadow-sm);
      border: 1px solid var(--border-light);
      margin-bottom: 1.5rem;
      transition: var(--transition);
    }}
    .event-card:hover {{
      box-shadow: var(--shadow-md);
    }}
    .event-header {{
      background: linear-gradient(135deg, var(--brown-dark), var(--brown-medium));
      padding: 1.25rem 1.5rem;
    }}
    .event-header h4 {{
      font-family: 'Playfair Display', serif;
      font-size: 1.1rem;
      color: var(--white);
      font-weight: 500;
      margin: 0;
    }}
    .event-body {{
      padding: 1.5rem;
    }}
    .event-body h4 {{
      font-family: 'Cormorant Garamond', serif;
      font-size: 1.05rem;
      font-weight: 600;
      color: var(--brown-medium);
      text-transform: uppercase;
      letter-spacing: 0.04em;
      margin-top: 1.25rem;
      margin-bottom: 0.5rem;
    }}
    .event-body h4:first-child {{
      margin-top: 0;
    }}
    .event-body p {{
      margin-bottom: 0.5rem;
    }}
    .event-body ul {{
      margin: 0.5rem 0 0.5rem 1.5rem;
    }}

    .activation-item {{
      background: rgba(240,232,222,0.3);
      border-radius: var(--radius-sm);
      padding: 1rem 1.25rem;
      margin: 0.75rem 0;
      border: 1px solid var(--border-light);
    }}
    .activation-item strong {{
      color: var(--brown-dark);
    }}

    /* ============================
       EMBAIXADORES — LEVELS
    ============================ */
    .level-card {{
      background: var(--white);
      border-radius: var(--radius-md);
      padding: 2rem;
      margin-bottom: 1.5rem;
      border: 1px solid var(--border-light);
      box-shadow: var(--shadow-sm);
      position: relative;
      overflow: hidden;
    }}
    .level-card::before {{
      content: '';
      position: absolute;
      top: 0;
      left: 0;
      right: 0;
      height: 4px;
      background: linear-gradient(90deg, var(--gold), var(--gold-light));
    }}
    .level-card h4 {{
      font-family: 'Playfair Display', serif;
      font-size: 1.2rem;
      color: var(--brown-dark);
      margin-bottom: 0.75rem;
    }}
    .level-card h5 {{
      font-family: 'Cormorant Garamond', serif;
      font-weight: 600;
      color: var(--brown-medium);
      text-transform: uppercase;
      letter-spacing: 0.04em;
      font-size: 0.9rem;
      margin-top: 1rem;
      margin-bottom: 0.5rem;
    }}
    .level-card p {{
      margin-bottom: 0.5rem;
    }}
    .level-card ul {{
      margin: 0.5rem 0 0.5rem 1.5rem;
    }}
    .level-card li {{
      margin-bottom: 0.3rem;
      font-size: 0.95rem;
    }}

    /* Timeline items */
    .timeline-item {{
      position: relative;
      padding-left: 2rem;
      margin-bottom: 1.5rem;
      border-left: 2px solid var(--border-light);
    }}
    .timeline-item::before {{
      content: '';
      position: absolute;
      left: -6px;
      top: 4px;
      width: 10px;
      height: 10px;
      border-radius: 50%;
      background: var(--gold);
      border: 2px solid var(--bg-cream);
    }}
    .timeline-item h5 {{
      font-family: 'Playfair Display', serif;
      font-size: 1.05rem;
      color: var(--brown-dark);
      margin-bottom: 0.5rem;
    }}
    .timeline-item p {{
      font-size: 0.95rem;
      margin-bottom: 0.4rem;
    }}

    /* ============================
       INVESTIMENTOS — TABLE
    ============================ */
    .budget-summary-cards {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(140px, 1fr));
      gap: 1rem;
      margin: 1.5rem 0;
    }}
    .summary-card {{
      background: var(--white);
      border-radius: var(--radius-md);
      padding: 1.25rem;
      text-align: center;
      box-shadow: var(--shadow-sm);
      border: 1px solid var(--border-light);
    }}
    .summary-value {{
      display: block;
      font-family: 'Playfair Display', serif;
      font-size: 1.4rem;
      font-weight: 700;
      color: var(--brown-dark);
      margin-bottom: 0.25rem;
    }}
    .summary-label {{
      display: block;
      font-family: 'Cormorant Garamond', serif;
      font-size: 0.85rem;
      color: var(--text-muted);
      text-transform: uppercase;
      letter-spacing: 0.06em;
    }}
    .budget-note {{
      font-size: 0.85rem;
      color: var(--text-muted);
      font-style: italic;
      text-align: center;
    }}

    .table-wrapper {{
      overflow-x: auto;
      margin: 1.5rem 0;
      border-radius: var(--radius-md);
      box-shadow: var(--shadow-sm);
      -webkit-overflow-scrolling: touch;
    }}

    .data-table {{
      width: 100%;
      border-collapse: collapse;
      font-size: 0.88rem;
      background: var(--white);
    }}
    .data-table th {{
      background: var(--brown-dark);
      color: var(--white);
      padding: 0.85rem 0.75rem;
      font-family: 'Cormorant Garamond', serif;
      font-weight: 600;
      text-transform: uppercase;
      letter-spacing: 0.04em;
      font-size: 0.8rem;
      white-space: nowrap;
      position: sticky;
      top: 0;
      z-index: 2;
    }}
    .data-table td {{
      padding: 0.65rem 0.75rem;
      border-bottom: 1px solid var(--border-light);
      white-space: nowrap;
    }}
    .data-table tbody tr:hover {{
      background: rgba(240,232,222,0.3);
    }}

    .budget-table .sticky-col {{
      position: sticky;
      left: 0;
      z-index: 1;
      background: inherit;
      min-width: 200px;
      white-space: normal;
    }}
    .budget-table th.sticky-col {{
      z-index: 3;
      background: var(--brown-dark);
    }}

    .category-row td {{
      background: rgba(201,168,76,0.1) !important;
      font-family: 'Cormorant Garamond', serif;
      font-weight: 700;
      color: var(--brown-dark);
      text-transform: uppercase;
      letter-spacing: 0.04em;
      font-size: 0.9rem;
      padding-top: 1rem;
    }}
    .item-name {{
      font-weight: 500;
      color: var(--text-body);
    }}
    .subtotal-row td {{
      font-weight: 700;
      background: rgba(201,168,76,0.06) !important;
      color: var(--brown-dark);
      border-top: 2px solid var(--gold-light);
    }}
    .total-row td {{
      font-weight: 700;
      background: var(--brown-dark) !important;
      color: var(--white) !important;
      font-size: 0.95rem;
      padding: 0.85rem 0.75rem;
    }}
    .balance-row td {{
      font-weight: 600;
      color: var(--gold-dark);
      background: rgba(201,168,76,0.04) !important;
    }}
    .total-col {{
      font-weight: 700;
      color: var(--brown-dark);
    }}
    .empty-cell {{
      color: var(--text-muted);
      text-align: center;
    }}

    /* ============================
       FOOTER
    ============================ */
    .site-footer {{
      background: var(--brown-dark);
      color: rgba(255,255,255,0.7);
      text-align: center;
      padding: 3rem 2rem;
      margin-top: 2rem;
    }}
    .footer-brand {{
      font-family: 'Playfair Display', serif;
      font-size: 1.5rem;
      font-weight: 600;
      color: var(--white);
      letter-spacing: 0.12em;
      margin-bottom: 0.5rem;
    }}
    .footer-tagline {{
      font-family: 'Cormorant Garamond', serif;
      font-size: 1rem;
      font-style: italic;
      color: var(--gold-light);
      margin-bottom: 1.5rem;
    }}
    .footer-divider {{
      width: 40px;
      height: 1px;
      background: var(--gold);
      margin: 0 auto 1.5rem;
      opacity: 0.5;
    }}
    .footer-info {{
      font-size: 0.85rem;
      line-height: 1.8;
    }}

    /* ============================
       UTILITIES & RESPONSIVE
    ============================ */
    hr {{
      border: none;
      height: 1px;
      background: linear-gradient(90deg, transparent, var(--border-light), transparent);
      margin: 2.5rem 0;
    }}

    @media (max-width: 768px) {{
      .content-section {{
        padding: 3rem 1rem;
      }}
      .hero {{
        padding: 1.5rem;
      }}
      .month-header {{
        padding: 1rem;
      }}
      .month-content {{
        padding: 0 1rem;
      }}
      .month-card.open .month-content {{
        padding: 0 1rem 1rem;
      }}
      .event-body {{
        padding: 1rem;
      }}
      .level-card {{
        padding: 1.25rem;
      }}
      .budget-summary-cards {{
        grid-template-columns: repeat(2, 1fr);
      }}
      .editorial-lines {{
        grid-template-columns: 1fr;
      }}
    }}

    @media print {{
      .main-nav {{ display: none; }}
      .hero {{ min-height: auto; padding: 2rem; }}
      .content-section {{ display: block !important; padding: 2rem 1rem; }}
      .month-content {{ max-height: none !important; padding: 0 1.5rem 1.5rem !important; }}
    }}
  </style>
</head>
<body>

  <!-- NAVIGATION -->
  <nav class="main-nav" id="mainNav">
    <div class="nav-inner">
      <a href="#" class="nav-brand" onclick="scrollToHero(); return false;">EVOESSENCE</a>
      <button class="nav-toggle" id="navToggle" onclick="toggleNav()" aria-label="Menu">
        <span></span><span></span><span></span>
      </button>
      <ul class="nav-links" id="navLinks">
        <li><a href="#campanhas" onclick="showSection('campanhas'); return false;">Campanhas</a></li>
        <li><a href="#eventos" onclick="showSection('eventos'); return false;">Eventos</a></li>
        <li><a href="#embaixadores" onclick="showSection('embaixadores'); return false;">Embaixadores</a></li>
        <li><a href="#investimentos" onclick="showSection('investimentos'); return false;">Investimentos</a></li>
      </ul>
    </div>
  </nav>

  <!-- HERO -->
  <header class="hero" id="hero">
    <div class="hero-content">
      <h1 class="hero-logo">Evoessence</h1>
      <p class="hero-tagline">Onde a presenca se torna movimento.</p>
      <div class="hero-divider"></div>
      <h2 class="hero-subtitle">Planejamento Anual</h2>
      <p class="hero-period">Maio 2026 &mdash; Abril 2027</p>
      <a href="#campanhas" class="hero-scroll" onclick="showSection('campanhas'); return false;">
        Explorar
        <svg viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round">
          <path d="M12 5v14M19 12l-7 7-7-7"/>
        </svg>
      </a>
    </div>
  </header>

  <div class="arabesque-divider"></div>

  <!-- SECTIONS -->
  {campanhas}

  {eventos}

  {embaixadores}

  {investimentos}

  <!-- FOOTER -->
  <footer class="site-footer">
    <div class="footer-brand">EVOESSENCE</div>
    <p class="footer-tagline">Onde a presenca se torna movimento.</p>
    <div class="footer-divider"></div>
    <div class="footer-info">
      <p>Planejamento Estrategico 2026/2027</p>
      <p>Campanhas &bull; Eventos &bull; Embaixadores &bull; Investimentos</p>
    </div>
  </footer>

  <script>
    /* ============================
       SECTION NAVIGATION
    ============================ */
    function showSection(id) {{
      document.querySelectorAll('.content-section').forEach(function(s) {{
        s.classList.remove('active');
      }});
      var target = document.getElementById(id);
      if (target) {{
        target.classList.add('active');
        setTimeout(function() {{
          target.scrollIntoView({{ behavior: 'smooth', block: 'start' }});
        }}, 50);
      }}
      document.querySelectorAll('.nav-links a').forEach(function(a) {{
        a.classList.remove('active');
        if (a.getAttribute('href') === '#' + id) {{
          a.classList.add('active');
        }}
      }});
      var navLinks = document.getElementById('navLinks');
      if (navLinks) navLinks.classList.remove('open');
    }}

    function scrollToHero() {{
      document.querySelectorAll('.content-section').forEach(function(s) {{
        s.classList.remove('active');
      }});
      document.querySelectorAll('.nav-links a').forEach(function(a) {{
        a.classList.remove('active');
      }});
      document.getElementById('hero').scrollIntoView({{ behavior: 'smooth' }});
    }}

    /* ============================
       ACCORDION (CAMPANHAS)
    ============================ */
    function toggleMonth(btn) {{
      var card = btn.closest('.month-card');
      var wasOpen = card.classList.contains('open');
      document.querySelectorAll('.month-card.open').forEach(function(c) {{
        c.classList.remove('open');
      }});
      if (!wasOpen) {{
        card.classList.add('open');
      }}
    }}

    /* ============================
       MOBILE NAV TOGGLE
    ============================ */
    function toggleNav() {{
      document.getElementById('navLinks').classList.toggle('open');
    }}

    /* ============================
       STICKY NAV SHADOW
    ============================ */
    window.addEventListener('scroll', function() {{
      var nav = document.getElementById('mainNav');
      if (window.scrollY > 20) {{
        nav.classList.add('scrolled');
      }} else {{
        nav.classList.remove('scrolled');
      }}
    }});

    /* ============================
       URL HASH SUPPORT
    ============================ */
    (function() {{
      var hash = window.location.hash.replace('#', '');
      if (hash && document.getElementById(hash)) {{
        showSection(hash);
      }}
    }})();
  </script>
</body>
</html>'''

output_path = os.path.join(DIR, "index.html")
with open(output_path, "w", encoding="utf-8") as f:
    f.write(html)

print(f"Built: {{output_path}}")
print(f"Size: {{len(html):,}} characters")
