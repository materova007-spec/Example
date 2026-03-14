<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>DataPyme — Base de datos para empresas que crecen</title>
<link href="https://fonts.googleapis.com/css2?family=Syne:wght@400;500;600;700;800&family=DM+Sans:ital,wght@0,300;0,400;0,500;1,400&display=swap" rel="stylesheet">
<style>
  :root {
    --blue-dark: #1a1a1a;
    --blue-mid: #2d2d2d;
    --blue-accent: #d42b2b;
    --blue-light: #f05555;
    --teal: #ff6b6b;
    --amber: #f5a623;
    --white: #ffffff;
    --gray-100: #f5f4f4;
    --gray-200: #e8e6e6;
    --gray-400: #999090;
    --gray-600: #4a4545;
    --text-primary: #1a1a1a;
    --text-secondary: #4a4545;
    --font-display: 'Syne', sans-serif;
    --font-body: 'DM Sans', sans-serif;
    --radius-sm: 8px;
    --radius-md: 14px;
    --radius-lg: 22px;
    --radius-xl: 32px;
  }

  *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

  html { scroll-behavior: smooth; }

  body {
    font-family: var(--font-body);
    color: var(--text-primary);
    background: var(--white);
    overflow-x: hidden;
    line-height: 1.6;
  }

  /* NAV */
  nav {
    position: fixed;
    top: 0; left: 0; right: 0;
    z-index: 100;
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 1rem 4rem;
    background: rgba(255,255,255,0.92);
    backdrop-filter: blur(12px);
    border-bottom: 1px solid rgba(10,22,40,0.06);
    transition: box-shadow 0.3s;
  }
  nav.scrolled { box-shadow: 0 4px 30px rgba(10,22,40,0.08); }
  .logo {
    font-family: var(--font-display);
    font-size: 22px;
    font-weight: 800;
    color: var(--blue-dark);
    letter-spacing: -0.5px;
    text-decoration: none;
  }
  .logo span { color: var(--blue-accent); }
  .nav-links { display: flex; gap: 2rem; list-style: none; }
  .nav-links a {
    font-size: 14px;
    font-weight: 500;
    color: var(--text-secondary);
    text-decoration: none;
    transition: color 0.2s;
  }
  .nav-links a:hover { color: var(--blue-accent); }
  .nav-cta {
    background: var(--blue-accent);
    color: white;
    border: none;
    padding: 10px 22px;
    border-radius: 50px;
    font-family: var(--font-body);
    font-size: 14px;
    font-weight: 500;
    cursor: pointer;
    transition: background 0.2s, transform 0.15s;
    text-decoration: none;
    display: inline-block;
  }
  .nav-cta:hover { background: #b81f1f; transform: translateY(-1px); }

  /* HERO */
  .hero {
    min-height: 100vh;
    padding: 9rem 4rem 5rem;
    background: var(--blue-dark);
    position: relative;
    overflow: hidden;
    display: flex;
    align-items: center;
  }
  .hero-bg {
    position: absolute;
    inset: 0;
    background:
      radial-gradient(ellipse 800px 600px at 70% 40%, rgba(212,43,43,0.18) 0%, transparent 70%),
      radial-gradient(ellipse 400px 400px at 20% 80%, rgba(180,30,30,0.1) 0%, transparent 60%);
    pointer-events: none;
  }
  .hero-grid {
    position: absolute;
    inset: 0;
    background-image:
      linear-gradient(rgba(255,255,255,0.03) 1px, transparent 1px),
      linear-gradient(90deg, rgba(255,255,255,0.03) 1px, transparent 1px);
    background-size: 60px 60px;
    pointer-events: none;
  }
  .hero-content {
    position: relative;
    z-index: 2;
    max-width: 680px;
  }
  .hero-badge {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    background: rgba(212,43,43,0.15);
    border: 1px solid rgba(212,43,43,0.3);
    color: #f08080;
    font-size: 13px;
    font-weight: 500;
    padding: 6px 16px;
    border-radius: 50px;
    margin-bottom: 2rem;
    animation: fadeUp 0.6s ease both;
  }
  .hero-badge::before {
    content: '';
    width: 7px; height: 7px;
    background: var(--teal);
    border-radius: 50%;
    animation: pulse 2s infinite;
  }
  @keyframes pulse {
    0%, 100% { opacity: 1; transform: scale(1); }
    50% { opacity: 0.6; transform: scale(1.3); }
  }
  .hero h1 {
    font-family: var(--font-display);
    font-size: clamp(42px, 5vw, 68px);
    font-weight: 800;
    color: var(--white);
    line-height: 1.1;
    letter-spacing: -1.5px;
    margin-bottom: 1.5rem;
    animation: fadeUp 0.6s 0.1s ease both;
  }
  .hero h1 em {
    font-style: normal;
    background: linear-gradient(135deg, var(--blue-light), var(--teal));
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
  }
  .hero p {
    font-size: 18px;
    color: rgba(255,255,255,0.65);
    max-width: 480px;
    margin-bottom: 2.5rem;
    line-height: 1.75;
    animation: fadeUp 0.6s 0.2s ease both;
  }
  .hero-btns {
    display: flex;
    gap: 14px;
    flex-wrap: wrap;
    animation: fadeUp 0.6s 0.3s ease both;
  }
  .btn-primary {
    background: var(--blue-accent);
    color: white;
    border: none;
    padding: 14px 32px;
    border-radius: 50px;
    font-family: var(--font-body);
    font-size: 15px;
    font-weight: 500;
    cursor: pointer;
    transition: all 0.2s;
    text-decoration: none;
    display: inline-block;
  }
  .btn-primary:hover { background: #b81f1f; transform: translateY(-2px); box-shadow: 0 8px 24px rgba(212,43,43,0.4); }
  .btn-outline {
    background: transparent;
    color: rgba(255,255,255,0.8);
    border: 1.5px solid rgba(255,255,255,0.25);
    padding: 14px 32px;
    border-radius: 50px;
    font-family: var(--font-body);
    font-size: 15px;
    font-weight: 500;
    cursor: pointer;
    transition: all 0.2s;
    text-decoration: none;
    display: inline-block;
  }
  .btn-outline:hover { border-color: rgba(255,255,255,0.6); color: white; background: rgba(255,255,255,0.05); }

  .hero-stats {
    display: flex;
    gap: 3rem;
    margin-top: 4rem;
    animation: fadeUp 0.6s 0.4s ease both;
    border-top: 1px solid rgba(255,255,255,0.08);
    padding-top: 2.5rem;
  }
  .hero-stat-num {
    font-family: var(--font-display);
    font-size: 32px;
    font-weight: 700;
    color: var(--white);
  }
  .hero-stat-label { font-size: 13px; color: rgba(255,255,255,0.45); margin-top: 2px; }

  /* Hero visual */
  .hero-visual {
    position: absolute;
    right: 4rem;
    top: 50%;
    transform: translateY(-50%);
    width: 460px;
    animation: fadeUp 0.8s 0.3s ease both;
    z-index: 2;
  }
  .dashboard-card {
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(255,255,255,0.1);
    border-radius: var(--radius-lg);
    padding: 1.5rem;
    backdrop-filter: blur(20px);
  }
  .db-header {
    display: flex;
    align-items: center;
    gap: 10px;
    margin-bottom: 1.5rem;
  }
  .db-dots { display: flex; gap: 6px; }
  .db-dot { width: 10px; height: 10px; border-radius: 50%; }
  .db-title { font-size: 12px; color: rgba(255,255,255,0.4); flex: 1; text-align: center; font-family: var(--font-body); }
  .db-table { width: 100%; border-collapse: collapse; }
  .db-table th {
    font-size: 11px;
    font-weight: 500;
    color: rgba(255,255,255,0.35);
    text-align: left;
    padding: 6px 10px;
    border-bottom: 1px solid rgba(255,255,255,0.07);
    text-transform: uppercase;
    letter-spacing: 0.5px;
  }
  .db-table td {
    font-size: 13px;
    color: rgba(255,255,255,0.75);
    padding: 9px 10px;
    border-bottom: 1px solid rgba(255,255,255,0.04);
    font-family: var(--font-body);
  }
  .db-table tr:last-child td { border-bottom: none; }
  .db-badge {
    font-size: 11px;
    padding: 2px 9px;
    border-radius: 20px;
    font-weight: 500;
    display: inline-block;
  }
  .badge-green { background: rgba(0,201,167,0.15); color: #ff6b6b; }
  .badge-amber { background: rgba(245,166,35,0.15); color: var(--amber); }
  .badge-blue { background: rgba(212,43,43,0.2); color: var(--blue-light); }
  .mini-chart {
    display: flex;
    align-items: flex-end;
    gap: 5px;
    height: 50px;
    margin-top: 1.25rem;
    padding-top: 1rem;
    border-top: 1px solid rgba(255,255,255,0.07);
  }
  .bar {
    flex: 1;
    border-radius: 3px 3px 0 0;
    background: rgba(212,43,43,0.3);
    transition: background 0.2s;
  }
  .bar:hover { background: var(--blue-accent); }
  .bar.active { background: var(--blue-accent); }

  @keyframes fadeUp {
    from { opacity: 0; transform: translateY(24px); }
    to { opacity: 1; transform: translateY(0); }
  }

  /* LOGOS STRIP */
  .logos-strip {
    padding: 2.5rem 4rem;
    background: var(--gray-100);
    border-bottom: 1px solid var(--gray-200);
    text-align: center;
  }
  .logos-strip p { font-size: 13px; color: var(--gray-400); margin-bottom: 1.5rem; text-transform: uppercase; letter-spacing: 1px; font-weight: 500; }
  .logos-row { display: flex; align-items: center; justify-content: center; gap: 3rem; flex-wrap: wrap; }
  .logo-item {
    font-family: var(--font-display);
    font-size: 16px;
    font-weight: 700;
    color: var(--gray-400);
    letter-spacing: -0.3px;
    opacity: 0.6;
  }

  /* SECTIONS */
  section { padding: 6rem 4rem; }
  .section-tag {
    display: inline-block;
    font-size: 12px;
    font-weight: 600;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    color: var(--blue-accent);
    margin-bottom: 1rem;
  }
  .section-title {
    font-family: var(--font-display);
    font-size: clamp(30px, 3.5vw, 44px);
    font-weight: 700;
    color: var(--text-primary);
    letter-spacing: -1px;
    line-height: 1.15;
    margin-bottom: 1rem;
  }
  .section-sub {
    font-size: 17px;
    color: var(--text-secondary);
    max-width: 520px;
    line-height: 1.7;
    margin-bottom: 3rem;
  }

  /* FEATURES */
  #caracteristicas { background: var(--white); }
  .features-layout {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 5rem;
    align-items: start;
    max-width: 1100px;
    margin: 0 auto;
  }
  .features-list { display: flex; flex-direction: column; gap: 1rem; }
  .feature-item {
    display: flex;
    gap: 1rem;
    padding: 1.25rem;
    border-radius: var(--radius-md);
    cursor: pointer;
    transition: background 0.2s;
    border: 1.5px solid transparent;
  }
  .feature-item:hover, .feature-item.active {
    background: var(--gray-100);
    border-color: var(--gray-200);
  }
  .feature-item.active { border-color: rgba(212,43,43,0.2); background: rgba(212,43,43,0.04); }
  .feature-icon-wrap {
    width: 44px; height: 44px;
    border-radius: var(--radius-sm);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 20px;
    flex-shrink: 0;
  }
  .feature-item h3 { font-family: var(--font-display); font-size: 16px; font-weight: 600; margin-bottom: 5px; }
  .feature-item p { font-size: 14px; color: var(--text-secondary); line-height: 1.6; }
  .features-preview {
    position: sticky;
    top: 100px;
    background: var(--blue-dark);
    border-radius: var(--radius-xl);
    padding: 2.5rem;
    min-height: 380px;
    display: flex;
    align-items: center;
    justify-content: center;
    overflow: hidden;
  }
  .preview-panel { width: 100%; animation: fadeUp 0.4s ease; }
  .preview-title { font-family: var(--font-display); font-size: 18px; font-weight: 600; color: white; margin-bottom: 1.5rem; }
  .preview-chart { height: 160px; display: flex; align-items: flex-end; gap: 8px; }
  .preview-bar {
    flex: 1;
    border-radius: 4px 4px 0 0;
    min-height: 20px;
    transition: height 0.4s ease;
  }
  .preview-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 10px 0;
    border-bottom: 1px solid rgba(255,255,255,0.07);
    font-size: 14px;
    color: rgba(255,255,255,0.7);
  }
  .preview-row:last-child { border-bottom: none; }
  .preview-val { font-weight: 600; color: white; }
  .progress-wrap { margin-top: 1rem; }
  .progress-row { display: flex; align-items: center; gap: 10px; margin-bottom: 10px; font-size: 13px; color: rgba(255,255,255,0.65); }
  .progress-bar { flex: 1; height: 6px; background: rgba(255,255,255,0.1); border-radius: 3px; overflow: hidden; }
  .progress-fill { height: 100%; border-radius: 3px; }

  /* HOW IT WORKS */
  #como-funciona { background: var(--gray-100); }
  .steps-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 2rem;
    max-width: 1000px;
    margin: 0 auto;
    position: relative;
  }
  .steps-grid::before {
    content: '';
    position: absolute;
    top: 28px;
    left: 10%;
    right: 10%;
    height: 2px;
    background: linear-gradient(90deg, var(--blue-accent), var(--teal));
    z-index: 0;
  }
  .step-card {
    text-align: center;
    position: relative;
    z-index: 1;
  }
  .step-num {
    width: 56px; height: 56px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-family: var(--font-display);
    font-size: 20px;
    font-weight: 700;
    margin: 0 auto 1.25rem;
    border: 3px solid var(--white);
  }
  .step-card h3 { font-family: var(--font-display); font-size: 16px; font-weight: 600; margin-bottom: 8px; }
  .step-card p { font-size: 14px; color: var(--text-secondary); line-height: 1.6; }

  /* PLANS */
  #planes { background: var(--white); }
  .plans-header { text-align: center; max-width: 500px; margin: 0 auto 3rem; }
  .plans-header .section-sub { margin: 0 auto; }
  .plans-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 1.5rem;
    max-width: 900px;
    margin: 0 auto;
  }
  .plan-card {
    background: var(--white);
    border: 1.5px solid var(--gray-200);
    border-radius: var(--radius-lg);
    padding: 2rem;
    transition: transform 0.2s, box-shadow 0.2s;
  }
  .plan-card:hover { transform: translateY(-4px); box-shadow: 0 16px 48px rgba(10,22,40,0.08); }
  .plan-card.popular {
    background: var(--blue-dark);
    border-color: var(--blue-dark);
    position: relative;
  }
  .popular-badge {
    position: absolute;
    top: -13px;
    left: 50%;
    transform: translateX(-50%);
    background: linear-gradient(135deg, #d42b2b, #8b1a1a);
    color: white;
    font-size: 11px;
    font-weight: 600;
    padding: 4px 16px;
    border-radius: 50px;
    white-space: nowrap;
  }
  .plan-name {
    font-family: var(--font-display);
    font-size: 15px;
    font-weight: 600;
    margin-bottom: 4px;
  }
  .plan-card.popular .plan-name { color: rgba(255,255,255,0.6); }
  .plan-price {
    font-family: var(--font-display);
    font-size: 42px;
    font-weight: 800;
    letter-spacing: -1px;
    line-height: 1;
    margin: 1rem 0 0.25rem;
  }
  .plan-card.popular .plan-price { color: white; }
  .plan-period { font-size: 13px; color: var(--gray-400); margin-bottom: 1.5rem; }
  .plan-card.popular .plan-period { color: rgba(255,255,255,0.4); }
  .plan-divider { height: 1px; background: var(--gray-200); margin: 1.5rem 0; }
  .plan-card.popular .plan-divider { background: rgba(255,255,255,0.1); }
  .plan-features { list-style: none; display: flex; flex-direction: column; gap: 10px; margin-bottom: 1.75rem; }
  .plan-features li { display: flex; align-items: center; gap: 10px; font-size: 14px; color: var(--text-secondary); }
  .plan-card.popular .plan-features li { color: rgba(255,255,255,0.75); }
  .check-icon { width: 18px; height: 18px; border-radius: 50%; background: rgba(0,201,167,0.15); display: flex; align-items: center; justify-content: center; flex-shrink: 0; color: #ff6b6b; font-size: 11px; font-weight: 700; }
  .plan-btn {
    width: 100%;
    padding: 12px;
    border-radius: 50px;
    font-family: var(--font-body);
    font-size: 14px;
    font-weight: 500;
    cursor: pointer;
    transition: all 0.2s;
    border: 1.5px solid var(--blue-accent);
    background: transparent;
    color: var(--blue-accent);
  }
  .plan-btn:hover { background: var(--blue-accent); color: white; }
  .plan-card.popular .plan-btn {
    background: white;
    color: var(--blue-dark);
    border-color: white;
  }
  .plan-card.popular .plan-btn:hover { background: rgba(255,255,255,0.9); }

  /* TESTIMONIALS */
  #testimonios { background: var(--gray-100); }
  .testi-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 1.5rem;
    max-width: 1000px;
    margin: 0 auto;
  }
  .testi-card {
    background: var(--white);
    border: 1px solid var(--gray-200);
    border-radius: var(--radius-lg);
    padding: 1.75rem;
    transition: transform 0.2s;
  }
  .testi-card:hover { transform: translateY(-3px); }
  .testi-stars { color: var(--amber); font-size: 15px; margin-bottom: 1rem; letter-spacing: 2px; }
  .testi-text {
    font-size: 15px;
    color: var(--text-secondary);
    line-height: 1.7;
    font-style: italic;
    margin-bottom: 1.5rem;
  }
  .testi-author { display: flex; align-items: center; gap: 12px; }
  .testi-avatar {
    width: 42px; height: 42px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-family: var(--font-display);
    font-size: 14px;
    font-weight: 700;
    flex-shrink: 0;
  }
  .testi-name { font-weight: 500; font-size: 14px; }
  .testi-role { font-size: 12px; color: var(--gray-400); margin-top: 2px; }

  /* FAQ */
  #faq { background: var(--white); }
  .faq-wrap { max-width: 680px; margin: 0 auto; }
  .faq-item {
    border-bottom: 1px solid var(--gray-200);
    overflow: hidden;
  }
  .faq-q {
    width: 100%;
    background: none;
    border: none;
    text-align: left;
    padding: 1.25rem 0;
    font-family: var(--font-body);
    font-size: 16px;
    font-weight: 500;
    color: var(--text-primary);
    cursor: pointer;
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 1rem;
  }
  .faq-q:hover { color: var(--blue-accent); }
  .faq-arrow { font-size: 18px; transition: transform 0.3s; flex-shrink: 0; color: var(--gray-400); }
  .faq-item.open .faq-arrow { transform: rotate(45deg); color: var(--blue-accent); }
  .faq-a {
    font-size: 15px;
    color: var(--text-secondary);
    line-height: 1.7;
    max-height: 0;
    overflow: hidden;
    transition: max-height 0.35s ease, padding 0.3s;
  }
  .faq-item.open .faq-a { max-height: 200px; padding-bottom: 1.25rem; }

  /* CTA */
  .cta-section {
    padding: 7rem 4rem;
    background: var(--blue-dark);
    text-align: center;
    position: relative;
    overflow: hidden;
  }
  .cta-section::before {
    content: '';
    position: absolute;
    inset: 0;
    background:
      radial-gradient(ellipse 600px 400px at 50% 50%, rgba(212,43,43,0.2) 0%, transparent 70%);
    pointer-events: none;
  }
  .cta-section h2 {
    font-family: var(--font-display);
    font-size: clamp(32px, 4vw, 52px);
    font-weight: 800;
    color: white;
    letter-spacing: -1px;
    margin-bottom: 1rem;
    position: relative;
  }
  .cta-section p { font-size: 17px; color: rgba(255,255,255,0.55); margin-bottom: 2.5rem; position: relative; }
  .cta-btns { display: flex; gap: 14px; justify-content: center; position: relative; flex-wrap: wrap; }
  .btn-white {
    background: white;
    color: var(--blue-dark);
    border: none;
    padding: 15px 36px;
    border-radius: 50px;
    font-family: var(--font-body);
    font-size: 15px;
    font-weight: 600;
    cursor: pointer;
    transition: all 0.2s;
    text-decoration: none;
    display: inline-block;
  }
  .btn-white:hover { background: rgba(255,255,255,0.9); transform: translateY(-2px); box-shadow: 0 8px 32px rgba(0,0,0,0.25); }
  .btn-ghost {
    background: transparent;
    color: rgba(255,255,255,0.75);
    border: 1.5px solid rgba(255,255,255,0.2);
    padding: 15px 36px;
    border-radius: 50px;
    font-family: var(--font-body);
    font-size: 15px;
    cursor: pointer;
    transition: all 0.2s;
  }
  .btn-ghost:hover { border-color: rgba(255,255,255,0.5); color: white; }

  /* CONTACT */
  #contacto { background: var(--gray-100); }
  .contact-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 5rem;
    max-width: 900px;
    margin: 0 auto;
    align-items: start;
  }
  .contact-info p { font-size: 15px; color: var(--text-secondary); line-height: 1.8; margin-bottom: 2rem; }
  .contact-item { display: flex; align-items: center; gap: 12px; margin-bottom: 1rem; font-size: 14px; color: var(--text-secondary); }
  .contact-icon { width: 38px; height: 38px; border-radius: var(--radius-sm); background: white; border: 1px solid var(--gray-200); display: flex; align-items: center; justify-content: center; font-size: 17px; flex-shrink: 0; }
  .contact-form { background: white; border: 1px solid var(--gray-200); border-radius: var(--radius-xl); padding: 2.5rem; }
  .form-group { margin-bottom: 1.25rem; }
  .form-group label { display: block; font-size: 13px; font-weight: 500; color: var(--text-primary); margin-bottom: 6px; }
  .form-group input, .form-group textarea, .form-group select {
    width: 100%;
    padding: 11px 16px;
    border: 1.5px solid var(--gray-200);
    border-radius: var(--radius-sm);
    font-family: var(--font-body);
    font-size: 14px;
    color: var(--text-primary);
    background: white;
    transition: border-color 0.2s;
    outline: none;
  }
  .form-group input:focus, .form-group textarea:focus, .form-group select:focus { border-color: var(--blue-accent); }
  .form-group textarea { resize: vertical; min-height: 100px; }
  .form-row { display: grid; grid-template-columns: 1fr 1fr; gap: 1rem; }
  .form-submit {
    width: 100%;
    padding: 13px;
    background: var(--blue-accent);
    color: white;
    border: none;
    border-radius: 50px;
    font-family: var(--font-body);
    font-size: 15px;
    font-weight: 500;
    cursor: pointer;
    transition: all 0.2s;
    margin-top: 0.5rem;
  }
  .form-submit:hover { background: #b81f1f; transform: translateY(-1px); }

  /* FOOTER */
  footer {
    background: var(--blue-dark);
    padding: 4rem 4rem 2rem;
    color: rgba(255,255,255,0.5);
  }
  .footer-grid {
    display: grid;
    grid-template-columns: 2fr 1fr 1fr 1fr;
    gap: 3rem;
    margin-bottom: 3rem;
  }
  .footer-brand .logo { display: block; margin-bottom: 1rem; }
  .footer-brand p { font-size: 14px; line-height: 1.7; max-width: 260px; }
  .footer-col h4 { font-family: var(--font-display); font-size: 14px; font-weight: 600; color: rgba(255,255,255,0.85); margin-bottom: 1rem; }
  .footer-col a { display: block; font-size: 14px; color: rgba(255,255,255,0.45); text-decoration: none; margin-bottom: 8px; transition: color 0.2s; }
  .footer-col a:hover { color: rgba(255,255,255,0.85); }
  .footer-bottom {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding-top: 2rem;
    border-top: 1px solid rgba(255,255,255,0.08);
    font-size: 13px;
    flex-wrap: wrap;
    gap: 1rem;
  }

  /* RESPONSIVE */
  @media (max-width: 900px) {
    nav { padding: 1rem 1.5rem; }
    .nav-links { display: none; }
    .hero { padding: 7rem 1.5rem 4rem; }
    .hero-visual { display: none; }
    section { padding: 4rem 1.5rem; }
    .features-layout { grid-template-columns: 1fr; }
    .features-preview { display: none; }
    .steps-grid { grid-template-columns: 1fr 1fr; }
    .steps-grid::before { display: none; }
    .plans-grid { grid-template-columns: 1fr; max-width: 380px; }
    .testi-grid { grid-template-columns: 1fr; }
    .contact-grid { grid-template-columns: 1fr; gap: 2rem; }
    .footer-grid { grid-template-columns: 1fr 1fr; }
    .logos-strip { padding: 2rem 1.5rem; }
    .cta-section { padding: 5rem 1.5rem; }
    .hero-stats { gap: 1.5rem; flex-wrap: wrap; }
  }
</style>
</head>
<body>

<!-- NAV -->
<nav id="navbar">
  <a href="#" class="logo">Data<span>Pyme</span></a>
  <ul class="nav-links">
    <li><a href="#caracteristicas">Características</a></li>
    <li><a href="#como-funciona">Cómo funciona</a></li>
    <li><a href="#planes">Planes</a></li>
    <li><a href="#testimonios">Clientes</a></li>
    <li><a href="#contacto">Contacto</a></li>
  </ul>
  <a href="#contacto" class="nav-cta">Prueba gratis 14 días</a>
</nav>

<!-- HERO -->
<section class="hero" id="inicio">
  <div class="hero-bg"></div>
  <div class="hero-grid"></div>
  <div class="hero-content">
    <div class="hero-badge">Plataforma activa en más de 12 países</div>
    <h1>La base de datos que <em>impulsa</em> tu empresa</h1>
    <p>Centraliza, organiza y analiza toda la información de tu negocio. Sin necesidad de un equipo técnico. Listo en minutos.</p>
    <div class="hero-btns">
      <a href="#contacto" class="btn-primary">Comenzar gratis →</a>
      <a href="#como-funciona" class="btn-outline">Ver cómo funciona</a>
    </div>
    <div class="hero-stats">
      <div>
        <div class="hero-stat-num">+500</div>
        <div class="hero-stat-label">Empresas activas</div>
      </div>
      <div>
        <div class="hero-stat-num">99.9%</div>
        <div class="hero-stat-label">Disponibilidad</div>
      </div>
      <div>
        <div class="hero-stat-num">3min</div>
        <div class="hero-stat-label">Tiempo de configuración</div>
      </div>
    </div>
  </div>

  <div class="hero-visual">
    <div class="dashboard-card">
      <div class="db-header">
        <div class="db-dots">
          <div class="db-dot" style="background:#ff5f57"></div>
          <div class="db-dot" style="background:#febc2e"></div>
          <div class="db-dot" style="background:#28c840"></div>
        </div>
        <div class="db-title">Panel de control — DataPyme</div>
      </div>
      <table class="db-table">
        <thead>
          <tr>
            <th>Cliente</th>
            <th>Producto</th>
            <th>Estado</th>
            <th>Total</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td>Ferretería Sol</td>
            <td>Inventario Pro</td>
            <td><span class="db-badge badge-green">Activo</span></td>
            <td>$1,240</td>
          </tr>
          <tr>
            <td>Dist. Andina</td>
            <td>Reportes Plus</td>
            <td><span class="db-badge badge-amber">Pendiente</span></td>
            <td>$890</td>
          </tr>
          <tr>
            <td>Moda Urbana</td>
            <td>Plan Básico</td>
            <td><span class="db-badge badge-green">Activo</span></td>
            <td>$290</td>
          </tr>
          <tr>
            <td>TechServicios</td>
            <td>Empresarial</td>
            <td><span class="db-badge badge-blue">Nuevo</span></td>
            <td>$2,100</td>
          </tr>
        </tbody>
      </table>
      <div class="mini-chart">
        <div class="bar" style="height:35%"></div>
        <div class="bar" style="height:55%"></div>
        <div class="bar" style="height:45%"></div>
        <div class="bar active" style="height:80%"></div>
        <div class="bar" style="height:65%"></div>
        <div class="bar" style="height:70%"></div>
        <div class="bar" style="height:90%"></div>
        <div class="bar active" style="height:85%"></div>
      </div>
    </div>
  </div>
</section>

<!-- LOGOS -->
<div class="logos-strip">
  <p>Empresas que ya confían en DataPyme</p>
  <div class="logos-row">
    <div class="logo-item">Ferretería Sol</div>
    <div class="logo-item">Dist. Andina</div>
    <div class="logo-item">Moda Urbana</div>
    <div class="logo-item">TechServ</div>
    <div class="logo-item">Grupo Merca</div>
    <div class="logo-item">AgroPlus</div>
  </div>
</div>

<!-- FEATURES -->
<section id="caracteristicas">
  <div class="features-layout">
    <div>
      <span class="section-tag">Características</span>
      <h2 class="section-title">Todo lo que necesitas en un solo lugar</h2>
      <p class="section-sub">Diseñado específicamente para PYMES que quieren crecer sin complicaciones técnicas.</p>
      <div class="features-list">
        <div class="feature-item active" onclick="setFeature(0, this)" data-feature="0">
          <div class="feature-icon-wrap" style="background:#fdf0f0">🗄️</div>
          <div>
            <h3>Almacenamiento en la nube</h3>
            <p>Accede a tus datos desde cualquier dispositivo. Backups automáticos cada hora sin costo adicional.</p>
          </div>
        </div>
        <div class="feature-item" onclick="setFeature(1, this)" data-feature="1">
          <div class="feature-icon-wrap" style="background:#fdf0f0">📊</div>
          <div>
            <h3>Reportes automáticos</h3>
            <p>Genera reportes de ventas, inventario y clientes en segundos. Exporta a PDF o Excel con un clic.</p>
          </div>
        </div>
        <div class="feature-item" onclick="setFeature(2, this)" data-feature="2">
          <div class="feature-icon-wrap" style="background:#FAEEDA">🔒</div>
          <div>
            <h3>Seguridad avanzada</h3>
            <p>Cifrado AES-256, control de accesos por roles y auditoría completa de cambios en tus datos.</p>
          </div>
        </div>
        <div class="feature-item" onclick="setFeature(3, this)" data-feature="3">
          <div class="feature-icon-wrap" style="background:#E1F5EE">⚡</div>
          <div>
            <h3>Integración con tus apps</h3>
            <p>Conecta con Excel, facturación electrónica, WhatsApp Business y más de 40 aplicaciones.</p>
          </div>
        </div>
      </div>
    </div>
    <div class="features-preview" id="featurePreview">
      <!-- Filled by JS -->
    </div>
  </div>
</section>

<!-- HOW IT WORKS -->
<section id="como-funciona">
  <div style="text-align:center; max-width:550px; margin: 0 auto 4rem;">
    <span class="section-tag">Cómo funciona</span>
    <h2 class="section-title">En 4 pasos, tu empresa organizada</h2>
    <p class="section-sub">Sin instalar servidores. Sin contratar técnicos. Empieza hoy mismo.</p>
  </div>
  <div class="steps-grid">
    <div class="step-card">
      <div class="step-num" style="background: linear-gradient(135deg, #d42b2b, #f05555); color:white;">1</div>
      <h3>Crea tu cuenta</h3>
      <p>Regístrate en menos de 2 minutos. Solo necesitas tu correo electrónico.</p>
    </div>
    <div class="step-card">
      <div class="step-num" style="background: linear-gradient(135deg, #f05555, #ff6b6b); color:white;">2</div>
      <h3>Importa tus datos</h3>
      <p>Sube tu información desde Excel, CSV o conecta tus sistemas actuales.</p>
    </div>
    <div class="step-card">
      <div class="step-num" style="background: linear-gradient(135deg, #ff6b6b, #8b1a1a); color:white;">3</div>
      <h3>Configura tu panel</h3>
      <p>Personaliza vistas, accesos de usuarios y notificaciones automáticas.</p>
    </div>
    <div class="step-card">
      <div class="step-num" style="background: linear-gradient(135deg, #2d2d2d, #d42b2b); color:white;">4</div>
      <h3>Crece con datos</h3>
      <p>Toma decisiones basadas en reportes en tiempo real. Escala sin límites.</p>
    </div>
  </div>
</section>

<!-- PLANS -->
<section id="planes">
  <div class="plans-header">
    <span class="section-tag">Planes y precios</span>
    <h2 class="section-title">Inversión que se paga sola</h2>
    <p class="section-sub">Sin contratos anuales. Sin sorpresas. Cancela cuando quieras.</p>
  </div>
  <div class="plans-grid">
    <div class="plan-card">
      <div class="plan-name">Básico</div>
      <div class="plan-price">$29</div>
      <div class="plan-period">por mes · hasta 5 usuarios</div>
      <div class="plan-divider"></div>
      <ul class="plan-features">
        <li><div class="check-icon">✓</div> 5 usuarios activos</li>
        <li><div class="check-icon">✓</div> 10 GB almacenamiento</li>
        <li><div class="check-icon">✓</div> Reportes básicos</li>
        <li><div class="check-icon">✓</div> Soporte por correo</li>
        <li><div class="check-icon">✓</div> Backup diario</li>
      </ul>
      <button class="plan-btn" onclick="document.getElementById('contacto').scrollIntoView({behavior:'smooth'})">Comenzar gratis</button>
    </div>
    <div class="plan-card popular">
      <div class="popular-badge">⭐ Más popular</div>
      <div class="plan-name">Profesional</div>
      <div class="plan-price" style="color:white">$79</div>
      <div class="plan-period">por mes · hasta 20 usuarios</div>
      <div class="plan-divider"></div>
      <ul class="plan-features">
        <li><div class="check-icon">✓</div> 20 usuarios activos</li>
        <li><div class="check-icon">✓</div> 100 GB almacenamiento</li>
        <li><div class="check-icon">✓</div> Reportes avanzados + PDF</li>
        <li><div class="check-icon">✓</div> Soporte 24/7 prioritario</li>
        <li><div class="check-icon">✓</div> Integraciones premium</li>
      </ul>
      <button class="plan-btn" onclick="document.getElementById('contacto').scrollIntoView({behavior:'smooth'})">Comenzar gratis</button>
    </div>
    <div class="plan-card">
      <div class="plan-name">Empresarial</div>
      <div class="plan-price">$199</div>
      <div class="plan-period">por mes · usuarios ilimitados</div>
      <div class="plan-divider"></div>
      <ul class="plan-features">
        <li><div class="check-icon">✓</div> Usuarios ilimitados</li>
        <li><div class="check-icon">✓</div> 1 TB almacenamiento</li>
        <li><div class="check-icon">✓</div> API personalizada</li>
        <li><div class="check-icon">✓</div> Gerente de cuenta dedicado</li>
        <li><div class="check-icon">✓</div> Implementación asistida</li>
      </ul>
      <button class="plan-btn" onclick="document.getElementById('contacto').scrollIntoView({behavior:'smooth'})">Hablar con ventas</button>
    </div>
  </div>
</section>

<!-- TESTIMONIALS -->
<section id="testimonios">
  <div style="text-align:center; max-width:520px; margin: 0 auto 3.5rem;">
    <span class="section-tag">Testimonios</span>
    <h2 class="section-title">Empresas reales, resultados reales</h2>
  </div>
  <div class="testi-grid">
    <div class="testi-card">
      <div class="testi-stars">★★★★★</div>
      <p class="testi-text">"Organizamos todo el inventario de nuestra ferretería en un día. El soporte es excelente y el precio muy accesible para lo que ofrece."</p>
      <div class="testi-author">
        <div class="testi-avatar" style="background:#fdf0f0; color:#c42525">MR</div>
        <div>
          <div class="testi-name">María Rodríguez</div>
          <div class="testi-role">Gerente · Ferretería La Unión</div>
        </div>
      </div>
    </div>
    <div class="testi-card">
      <div class="testi-stars">★★★★★</div>
      <p class="testi-text">"Los reportes automáticos nos ahorraron más de 10 horas semanales. Hoy tomamos decisiones con datos reales, no con suposiciones."</p>
      <div class="testi-author">
        <div class="testi-avatar" style="background:#fdf0f0; color:#8b1a1a">CL</div>
        <div>
          <div class="testi-name">Carlos López</div>
          <div class="testi-role">Director · Distribuidora Andina</div>
        </div>
      </div>
    </div>
    <div class="testi-card">
      <div class="testi-stars">★★★★★</div>
      <p class="testi-text">"Fácil de implementar sin necesitar un técnico. Nuestro equipo lo aprendió a usar en una tarde. La mejor inversión del año para nuestra empresa."</p>
      <div class="testi-author">
        <div class="testi-avatar" style="background:#fdf0f0; color:#8b1a1a">AP</div>
        <div>
          <div class="testi-name">Ana Pérez</div>
          <div class="testi-role">Fundadora · Consultora APC</div>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- FAQ -->
<section id="faq">
  <div style="text-align:center; max-width:500px; margin: 0 auto 3rem;">
    <span class="section-tag">FAQ</span>
    <h2 class="section-title">Preguntas frecuentes</h2>
  </div>
  <div class="faq-wrap">
    <div class="faq-item">
      <button class="faq-q" onclick="toggleFaq(this)">¿Necesito conocimientos técnicos para usar DataPyme? <span class="faq-arrow">+</span></button>
      <div class="faq-a">No. DataPyme está diseñado para que cualquier persona pueda usarlo sin experiencia técnica. La interfaz es intuitiva y ofrecemos tutoriales en video paso a paso. También tienes soporte disponible para resolver cualquier duda.</div>
    </div>
    <div class="faq-item">
      <button class="faq-q" onclick="toggleFaq(this)">¿Puedo importar mis datos existentes desde Excel? <span class="faq-arrow">+</span></button>
      <div class="faq-a">Sí, puedes importar archivos Excel, CSV y Google Sheets de forma directa. También ofrecemos migración asistida gratuita para los planes Profesional y Empresarial, donde nuestro equipo te ayuda a trasladar todos tus datos correctamente.</div>
    </div>
    <div class="faq-item">
      <button class="faq-q" onclick="toggleFaq(this)">¿Mis datos están seguros en la nube? <span class="faq-arrow">+</span></button>
      <div class="faq-a">Absolutamente. Utilizamos cifrado AES-256 (el mismo estándar que usan los bancos), servidores redundantes en múltiples ubicaciones, backups automáticos cada hora, y monitoreo 24/7. Tus datos nunca se comparten con terceros.</div>
    </div>
    <div class="faq-item">
      <button class="faq-q" onclick="toggleFaq(this)">¿Puedo cancelar en cualquier momento? <span class="faq-arrow">+</span></button>
      <div class="faq-a">Sí, sin penalizaciones ni contratos de permanencia. Puedes cancelar tu suscripción cuando quieras desde tu panel de control. Si cancelas, conservas acceso hasta el final del período pagado y puedes exportar todos tus datos.</div>
    </div>
    <div class="faq-item">
      <button class="faq-q" onclick="toggleFaq(this)">¿Qué pasa si necesito más usuarios o almacenamiento? <span class="faq-arrow">+</span></button>
      <div class="faq-a">Puedes cambiar de plan en cualquier momento desde tu panel de control. El cambio es inmediato y el cobro se prorratea automáticamente. Si ningún plan se ajusta exactamente, contáctanos para crear un plan personalizado para tu empresa.</div>
    </div>
  </div>
</section>

<!-- CTA -->
<div class="cta-section">
  <h2>Empieza hoy, gratis por 14 días</h2>
  <p>Sin tarjeta de crédito. Sin contratos. Sin complicaciones.</p>
  <div class="cta-btns">
    <a href="#contacto" class="btn-white">Crear cuenta gratis →</a>
    <a href="#planes" class="btn-ghost">Ver planes y precios</a>
  </div>
</div>

<!-- CONTACT -->
<section id="contacto">
  <div class="contact-grid">
    <div class="contact-info">
      <span class="section-tag">Contacto</span>
      <h2 class="section-title">Hablemos de tu empresa</h2>
      <p>¿Tienes preguntas o quieres una demo personalizada? Nuestro equipo responde en menos de 2 horas hábiles.</p>
      <div class="contact-item">
        <div class="contact-icon">📧</div>
        <a href="/cdn-cgi/l/email-protection" class="__cf_email__" data-cfemail="7f1710131e3f1b1e0b1e0f06121a511c1012">[email&#160;protected]</a>
      </div>
      <div class="contact-item">
        <div class="contact-icon">📞</div>
        +57 (1) 234-5678
      </div>
      <div class="contact-item">
        <div class="contact-icon">💬</div>
        Chat en vivo · Lun–Vie 8am–8pm
      </div>
      <div class="contact-item">
        <div class="contact-icon">📍</div>
        Bogotá, Colombia · Atención internacional
      </div>
    </div>
    <div>
      <form class="contact-form" onsubmit="submitForm(event)">
        <div class="form-row">
          <div class="form-group">
            <label>Nombre</label>
            <input type="text" placeholder="Tu nombre" required>
          </div>
          <div class="form-group">
            <label>Empresa</label>
            <input type="text" placeholder="Nombre de tu empresa" required>
          </div>
        </div>
        <div class="form-group">
          <label>Correo electrónico</label>
          <input type="email" placeholder="tu@empresa.com" required>
        </div>
        <div class="form-group">
          <label>¿Qué necesitas?</label>
          <select>
            <option>Demo gratuita del producto</option>
            <option>Información sobre planes</option>
            <option>Soporte técnico</option>
            <option>Plan personalizado</option>
          </select>
        </div>
        <div class="form-group">
          <label>Mensaje (opcional)</label>
          <textarea placeholder="Cuéntanos sobre tu empresa..."></textarea>
        </div>
        <button type="submit" class="form-submit" id="submitBtn">Enviar mensaje →</button>
      </form>
    </div>
  </div>
</section>

<!-- FOOTER -->
<footer>
  <div class="footer-grid">
    <div class="footer-brand">
      <a href="#" class="logo">Data<span>Pyme</span></a>
      <p>La plataforma de base de datos diseñada para que las pequeñas y medianas empresas crezcan con la fuerza de sus datos.</p>
    </div>
    <div class="footer-col">
      <h4>Producto</h4>
      <a href="#caracteristicas">Características</a>
      <a href="#planes">Planes</a>
      <a href="#como-funciona">Cómo funciona</a>
      <a href="#">Novedades</a>
    </div>
    <div class="footer-col">
      <h4>Empresa</h4>
      <a href="#">Sobre nosotros</a>
      <a href="#">Blog</a>
      <a href="#">Casos de éxito</a>
      <a href="#contacto">Contacto</a>
    </div>
    <div class="footer-col">
      <h4>Legal</h4>
      <a href="#">Privacidad</a>
      <a href="#">Términos de uso</a>
      <a href="#">Seguridad</a>
      <a href="#">Cookies</a>
    </div>
  </div>
  <div class="footer-bottom">
    <p>© 2025 DataPyme · Todos los derechos reservados</p>
    <p>Hecho con ♥ para las PYMES de América Latina</p>
  </div>
</footer>

<script data-cfasync="false" src="/cdn-cgi/scripts/5c5dd728/cloudflare-static/email-decode.min.js"></script><script>
  // Nav scroll
  window.addEventListener('scroll', () => {
    document.getElementById('navbar').classList.toggle('scrolled', window.scrollY > 20);
  });

  // Feature previews
  const featurePreviews = [
    `<div class="preview-panel">
      <div class="preview-title">Almacenamiento en tiempo real</div>
      <div class="preview-row"><span>Registros totales</span><span class="preview-val">48,320</span></div>
      <div class="preview-row"><span>Almacenamiento usado</span><span class="preview-val">4.2 GB / 10 GB</span></div>
      <div class="preview-row"><span>Último backup</span><span class="preview-val">Hace 23 min</span></div>
      <div class="progress-wrap">
        <div class="progress-row"><span style="min-width:80px">Clientes</span><div class="progress-bar"><div class="progress-fill" style="width:72%;background:#d42b2b"></div></div><span>72%</span></div>
        <div class="progress-row"><span style="min-width:80px">Inventario</span><div class="progress-bar"><div class="progress-fill" style="width:45%;background:#ff6b6b"></div></div><span>45%</span></div>
        <div class="progress-row"><span style="min-width:80px">Ventas</span><div class="progress-bar"><div class="progress-fill" style="width:88%;background:#f5a623"></div></div><span>88%</span></div>
      </div>
    </div>`,
    `<div class="preview-panel">
      <div class="preview-title">Ventas del mes — Reporte automático</div>
      <div class="preview-chart">
        ${[40,60,45,75,55,80,95,70,85,90,65,100].map((h,i) =>
          `<div style="flex:1;height:${h}%;border-radius:3px 3px 0 0;background:${i===11?'#ff6b6b':'rgba(212,43,43,0.4)'}"></div>`
        ).join('')}
      </div>
      <div class="preview-row" style="margin-top:1rem"><span>Total mes</span><span class="preview-val">$124,500</span></div>
      <div class="preview-row"><span>vs mes anterior</span><span class="preview-val" style="color:#ff6b6b">+18.4%</span></div>
    </div>`,
    `<div class="preview-panel">
      <div class="preview-title">Seguridad y permisos</div>
      <div class="preview-row"><span>Cifrado</span><span class="preview-val" style="color:#ff6b6b">AES-256 ✓</span></div>
      <div class="preview-row"><span>Autenticación 2FA</span><span class="preview-val" style="color:#ff6b6b">Activa ✓</span></div>
      <div class="preview-row"><span>Accesos de usuarios</span><span class="preview-val">3 roles activos</span></div>
      <div class="preview-row"><span>Último acceso</span><span class="preview-val">Hoy 10:42am</span></div>
      <div class="preview-row"><span>Intentos fallidos</span><span class="preview-val" style="color:#ff6b6b">0</span></div>
    </div>`,
    `<div class="preview-panel">
      <div class="preview-title">Integraciones activas</div>
      <div class="preview-row"><span>📊 Excel / Google Sheets</span><span class="preview-val" style="color:#ff6b6b">Conectado</span></div>
      <div class="preview-row"><span>🧾 Facturación electrónica</span><span class="preview-val" style="color:#ff6b6b">Conectado</span></div>
      <div class="preview-row"><span>💬 WhatsApp Business</span><span class="preview-val" style="color:#ff6b6b">Conectado</span></div>
      <div class="preview-row"><span>📦 Shopify</span><span class="preview-val" style="color:#f5a623">Disponible</span></div>
    </div>`
  ];

  function setFeature(idx, el) {
    document.querySelectorAll('.feature-item').forEach(i => i.classList.remove('active'));
    el.classList.add('active');
    document.getElementById('featurePreview').innerHTML = featurePreviews[idx];
  }
  setFeature(0, document.querySelector('.feature-item'));

  // FAQ
  function toggleFaq(btn) {
    const item = btn.parentElement;
    const isOpen = item.classList.contains('open');
    document.querySelectorAll('.faq-item').forEach(i => i.classList.remove('open'));
    if (!isOpen) item.classList.add('open');
  }

  // Form submit
  function submitForm(e) {
    e.preventDefault();
    const btn = document.getElementById('submitBtn');
    btn.textContent = '✓ Mensaje enviado — Te contactaremos pronto';
    btn.style.background = '#8b1a1a';
    btn.disabled = true;
  }
</script>

<!-- ===== CHATBOT IA ===== -->
<style>
  #chat-bubble {
    position: fixed;
    bottom: 28px;
    right: 28px;
    z-index: 9999;
    display: flex;
    flex-direction: column;
    align-items: flex-end;
    gap: 12px;
    font-family: 'DM Sans', sans-serif;
  }
  #chat-toggle {
    width: 58px;
    height: 58px;
    border-radius: 50%;
    background: #d42b2b;
    border: none;
    cursor: pointer;
    display: flex;
    align-items: center;
    justify-content: center;
    box-shadow: 0 6px 24px rgba(212,43,43,0.4);
    transition: transform 0.2s, background 0.2s;
    flex-shrink: 0;
  }
  #chat-toggle:hover { transform: scale(1.08); background: #b81f1f; }
  #chat-toggle svg { width: 26px; height: 26px; fill: white; transition: opacity 0.2s; }
  #chat-window {
    width: 360px;
    max-height: 520px;
    background: #fff;
    border-radius: 20px;
    box-shadow: 0 20px 60px rgba(0,0,0,0.15);
    display: flex;
    flex-direction: column;
    overflow: hidden;
    border: 1px solid #e8e6e6;
    opacity: 0;
    transform: translateY(16px) scale(0.97);
    pointer-events: none;
    transition: opacity 0.25s, transform 0.25s;
  }
  #chat-window.open {
    opacity: 1;
    transform: translateY(0) scale(1);
    pointer-events: all;
  }
  .chat-header {
    background: #1a1a1a;
    padding: 16px 18px;
    display: flex;
    align-items: center;
    gap: 12px;
  }
  .chat-avatar {
    width: 36px; height: 36px;
    border-radius: 50%;
    background: #d42b2b;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 16px;
    flex-shrink: 0;
  }
  .chat-header-info { flex: 1; }
  .chat-header-name { font-size: 14px; font-weight: 600; color: #fff; }
  .chat-header-status { font-size: 12px; color: rgba(255,255,255,0.5); display: flex; align-items: center; gap: 5px; }
  .chat-status-dot { width: 7px; height: 7px; border-radius: 50%; background: #ff6b6b; animation: pulse 2s infinite; }
  .chat-close { background: none; border: none; color: rgba(255,255,255,0.5); font-size: 20px; cursor: pointer; padding: 4px; line-height: 1; }
  .chat-close:hover { color: white; }
  .chat-messages {
    flex: 1;
    overflow-y: auto;
    padding: 16px;
    display: flex;
    flex-direction: column;
    gap: 10px;
    background: #faf9f9;
    min-height: 280px;
    max-height: 340px;
  }
  .msg {
    display: flex;
    gap: 8px;
    align-items: flex-end;
  }
  .msg.user { flex-direction: row-reverse; }
  .msg-avatar {
    width: 28px; height: 28px;
    border-radius: 50%;
    background: #d42b2b;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 12px;
    color: white;
    font-weight: 600;
    flex-shrink: 0;
  }
  .msg-bubble {
    max-width: 78%;
    padding: 10px 14px;
    border-radius: 16px;
    font-size: 14px;
    line-height: 1.55;
    color: #1a1a1a;
    background: white;
    border: 1px solid #e8e6e6;
    border-bottom-left-radius: 4px;
  }
  .msg.user .msg-bubble {
    background: #d42b2b;
    color: white;
    border: none;
    border-bottom-right-radius: 4px;
    border-bottom-left-radius: 16px;
  }
  .msg-typing .msg-bubble {
    display: flex;
    gap: 5px;
    align-items: center;
    padding: 12px 16px;
  }
  .typing-dot {
    width: 7px; height: 7px;
    border-radius: 50%;
    background: #999090;
    animation: typingAnim 1.2s infinite;
  }
  .typing-dot:nth-child(2) { animation-delay: 0.2s; }
  .typing-dot:nth-child(3) { animation-delay: 0.4s; }
  @keyframes typingAnim {
    0%, 80%, 100% { transform: scale(1); opacity: 0.5; }
    40% { transform: scale(1.3); opacity: 1; }
  }
  .chat-input-area {
    padding: 12px 14px;
    border-top: 1px solid #e8e6e6;
    display: flex;
    gap: 8px;
    background: white;
  }
  #chat-input {
    flex: 1;
    border: 1.5px solid #e8e6e6;
    border-radius: 50px;
    padding: 9px 16px;
    font-family: 'DM Sans', sans-serif;
    font-size: 14px;
    outline: none;
    color: #1a1a1a;
    transition: border-color 0.2s;
    background: #faf9f9;
  }
  #chat-input:focus { border-color: #d42b2b; background: white; }
  #chat-send {
    width: 38px; height: 38px;
    border-radius: 50%;
    background: #d42b2b;
    border: none;
    cursor: pointer;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
    transition: background 0.2s, transform 0.15s;
  }
  #chat-send:hover { background: #b81f1f; transform: scale(1.05); }
  #chat-send svg { width: 16px; height: 16px; fill: white; }
  .chat-suggestions {
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
    padding: 0 16px 12px;
    background: #faf9f9;
  }
  .suggestion-btn {
    background: white;
    border: 1px solid #e8e6e6;
    border-radius: 50px;
    padding: 5px 12px;
    font-size: 12px;
    color: #4a4545;
    cursor: pointer;
    font-family: 'DM Sans', sans-serif;
    transition: all 0.2s;
  }
  .suggestion-btn:hover { border-color: #d42b2b; color: #d42b2b; background: #fdf0f0; }
</style>

<div id="chat-bubble">
  <div id="chat-window">
    <div class="chat-header">
      <div class="chat-avatar">🤖</div>
      <div class="chat-header-info">
        <div class="chat-header-name">Asistente DataPyme</div>
        <div class="chat-header-status"><span class="chat-status-dot"></span>En línea ahora</div>
      </div>
      <button class="chat-close" onclick="toggleChat()">×</button>
    </div>
    <div class="chat-messages" id="chatMessages"></div>
    <div class="chat-suggestions" id="chatSuggestions">
      <button class="suggestion-btn" onclick="sendSuggestion('¿Qué planes tienen?')">💳 ¿Qué planes tienen?</button>
      <button class="suggestion-btn" onclick="sendSuggestion('¿Cómo funciona DataPyme?')">⚡ ¿Cómo funciona?</button>
      <button class="suggestion-btn" onclick="sendSuggestion('¿Tienen prueba gratis?')">🎁 ¿Prueba gratis?</button>
    </div>
    <div class="chat-input-area">
      <input type="text" id="chat-input" placeholder="Escribe tu pregunta..." onkeydown="if(event.key==='Enter') sendMessage()" />
      <button id="chat-send" onclick="sendMessage()">
        <svg viewBox="0 0 24 24"><path d="M2 21l21-9L2 3v7l15 2-15 2z"/></svg>
      </button>
    </div>
  </div>
  <button id="chat-toggle" onclick="toggleChat()">
    <svg id="icon-chat" viewBox="0 0 24 24"><path d="M20 2H4c-1.1 0-2 .9-2 2v18l4-4h14c1.1 0 2-.9 2-2V4c0-1.1-.9-2-2-2zm-2 12H6v-2h12v2zm0-3H6V9h12v2zm0-3H6V6h12v2z"/></svg>
    <svg id="icon-close" viewBox="0 0 24 24" style="display:none"><path d="M19 6.41L17.59 5 12 10.59 6.41 5 5 6.41 10.59 12 5 17.59 6.41 19 12 13.41 17.59 19 19 17.59 13.41 12z"/></svg>
  </button>
</div>

<script>
  const SYSTEM_PROMPT = `Eres el asistente virtual de DataPyme, una plataforma de base de datos en la nube diseñada para pequeñas y medianas empresas (PYMES). Tu objetivo es ayudar a los visitantes a entender el producto, resolver dudas y motivarlos a registrarse.

Información clave de DataPyme:
- Es una base de datos en la nube, sin necesidad de servidores ni conocimientos técnicos
- Se configura en menos de 3 minutos
- Más de 500 empresas activas, disponibilidad 99.9%
- Planes: Básico $29/mes (5 usuarios, 10GB), Profesional $79/mes (20 usuarios, 100GB), Empresarial $199/mes (ilimitado, 1TB)
- Prueba gratuita de 14 días sin tarjeta de crédito
- Características: almacenamiento en la nube, reportes automáticos, seguridad AES-256, integraciones con Excel, facturación electrónica, WhatsApp Business
- Soporte 24/7 en planes Profesional y Empresarial
- Cancelación en cualquier momento sin penalización
- Backups automáticos cada hora

Responde siempre en español, de forma amigable, concisa y profesional. Si el usuario quiere contratar o saber más, invítalo a llenar el formulario de contacto o llamar al +57 (1) 234-5678. Máximo 3 oraciones por respuesta.`;

  let chatHistory = [];
  let chatOpen = false;

  function toggleChat() {
    chatOpen = !chatOpen;
    document.getElementById('chat-window').classList.toggle('open', chatOpen);
    document.getElementById('icon-chat').style.display = chatOpen ? 'none' : 'block';
    document.getElementById('icon-close').style.display = chatOpen ? 'block' : 'none';
    if (chatOpen && chatHistory.length === 0) {
      addMessage('bot', '¡Hola! 👋 Soy el asistente de DataPyme. ¿En qué puedo ayudarte hoy?');
    }
    if (chatOpen) setTimeout(() => document.getElementById('chat-input').focus(), 300);
  }

  function addMessage(role, text) {
    const msgs = document.getElementById('chatMessages');
    const div = document.createElement('div');
    div.className = 'msg ' + (role === 'user' ? 'user' : 'bot');
    div.innerHTML = role === 'user'
      ? `<div class="msg-avatar">Tú</div><div class="msg-bubble">${text}</div>`
      : `<div class="msg-avatar">🤖</div><div class="msg-bubble">${text}</div>`;
    msgs.appendChild(div);
    msgs.scrollTop = msgs.scrollHeight;
  }

  function addTyping() {
    const msgs = document.getElementById('chatMessages');
    const div = document.createElement('div');
    div.className = 'msg bot msg-typing';
    div.id = 'typing-indicator';
    div.innerHTML = `<div class="msg-avatar">🤖</div><div class="msg-bubble"><div class="typing-dot"></div><div class="typing-dot"></div><div class="typing-dot"></div></div>`;
    msgs.appendChild(div);
    msgs.scrollTop = msgs.scrollHeight;
  }

  function removeTyping() {
    const t = document.getElementById('typing-indicator');
    if (t) t.remove();
  }

  function sendSuggestion(text) {
    document.getElementById('chatSuggestions').style.display = 'none';
    document.getElementById('chat-input').value = text;
    sendMessage();
  }

  async function sendMessage() {
    const input = document.getElementById('chat-input');
    const text = input.value.trim();
    if (!text) return;
    input.value = '';
    addMessage('user', text);
    chatHistory.push({ role: 'user', content: text });
    addTyping();
    input.disabled = true;

    try {
      const response = await fetch('https://api.anthropic.com/v1/messages', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          model: 'claude-sonnet-4-20250514',
          max_tokens: 300,
          system: SYSTEM_PROMPT,
          messages: chatHistory
        })
      });
      const data = await response.json();
      const reply = data.content?.[0]?.text || 'Lo siento, hubo un error. Intenta de nuevo.';
      removeTyping();
      addMessage('bot', reply);
      chatHistory.push({ role: 'assistant', content: reply });
    } catch (err) {
      removeTyping();
      addMessage('bot', 'Hubo un problema de conexión. Por favor escríbenos a hola@datapyme.com 📧');
    }
    input.disabled = false;
    input.focus();
  }
</script>

</body>
</html>