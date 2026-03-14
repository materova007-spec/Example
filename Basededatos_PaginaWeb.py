<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>DataPyme — Base de datos para empresas que crecen</title>
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; }
  html { scroll-behavior: smooth; }
  body { font-family: Arial, sans-serif; color: #1a1a1a; background: #fff; overflow-x: hidden; line-height: 1.6; }

  /* NAV */
  nav {
    position: fixed; top: 0; left: 0; right: 0; z-index: 100;
    display: flex; justify-content: space-between; align-items: center;
    padding: 1rem 4rem;
    background: rgba(255,255,255,0.95);
    border-bottom: 1px solid #e8e6e6;
    transition: box-shadow 0.3s;
  }
  nav.scrolled { box-shadow: 0 4px 20px rgba(0,0,0,0.08); }
  .logo { font-size: 22px; font-weight: 900; color: #1a1a1a; text-decoration: none; letter-spacing: -0.5px; }
  .logo span { color: #d42b2b; }
  .nav-links { display: flex; gap: 2rem; list-style: none; }
  .nav-links a { font-size: 14px; color: #4a4545; text-decoration: none; }
  .nav-links a:hover { color: #d42b2b; }
  .nav-cta {
    background: #d42b2b; color: #fff; border: none;
    padding: 10px 22px; border-radius: 50px;
    font-size: 14px; font-weight: 600; cursor: pointer;
    text-decoration: none; display: inline-block;
  }
  .nav-cta:hover { background: #b81f1f; }

  /* HERO */
  .hero {
    min-height: 100vh; padding: 9rem 4rem 5rem;
    background: #1a1a1a;
    position: relative; overflow: hidden;
    display: flex; align-items: center;
  }
  .hero-glow-1 {
    position: absolute; width: 700px; height: 500px;
    background: radial-gradient(ellipse, rgba(212,43,43,0.2) 0%, transparent 70%);
    top: 10%; right: 5%; pointer-events: none;
  }
  .hero-glow-2 {
    position: absolute; width: 400px; height: 400px;
    background: radial-gradient(ellipse, rgba(180,30,30,0.12) 0%, transparent 60%);
    bottom: 10%; left: 5%; pointer-events: none;
  }
  .hero-content { position: relative; z-index: 2; max-width: 620px; }
  .hero-badge {
    display: inline-flex; align-items: center; gap: 8px;
    background: rgba(212,43,43,0.15); border: 1px solid rgba(212,43,43,0.3);
    color: #f08080; font-size: 13px; font-weight: 600;
    padding: 6px 16px; border-radius: 50px; margin-bottom: 2rem;
  }
  .badge-dot {
    width: 7px; height: 7px; border-radius: 50%; background: #ff6b6b;
    animation: pulse 2s infinite;
  }
  @keyframes pulse { 0%,100%{opacity:1;transform:scale(1)} 50%{opacity:0.6;transform:scale(1.3)} }
  .hero h1 {
    font-size: 58px; font-weight: 900; color: #fff;
    line-height: 1.1; letter-spacing: -1.5px; margin-bottom: 1.5rem;
  }
  .hero h1 em { font-style: normal; color: #ff6b6b; }
  .hero p { font-size: 18px; color: rgba(255,255,255,0.65); max-width: 480px; margin-bottom: 2.5rem; line-height: 1.75; }
  .hero-btns { display: flex; gap: 14px; flex-wrap: wrap; }
  .btn-red {
    background: #d42b2b; color: #fff; border: none;
    padding: 14px 32px; border-radius: 50px;
    font-size: 15px; font-weight: 700; cursor: pointer;
    text-decoration: none; display: inline-block;
  }
  .btn-red:hover { background: #b81f1f; }
  .btn-outline-w {
    background: transparent; color: rgba(255,255,255,0.8);
    border: 1.5px solid rgba(255,255,255,0.3);
    padding: 14px 32px; border-radius: 50px;
    font-size: 15px; cursor: pointer;
    text-decoration: none; display: inline-block;
  }
  .btn-outline-w:hover { border-color: rgba(255,255,255,0.7); color: #fff; }
  .hero-stats {
    display: flex; gap: 3rem; margin-top: 4rem;
    border-top: 1px solid rgba(255,255,255,0.1); padding-top: 2.5rem;
    flex-wrap: wrap;
  }
  .stat-num { font-size: 32px; font-weight: 900; color: #fff; }
  .stat-label { font-size: 13px; color: rgba(255,255,255,0.45); margin-top: 2px; }

  /* HERO VISUAL */
  .hero-visual {
    position: absolute; right: 4rem; top: 50%; transform: translateY(-50%);
    width: 440px; z-index: 2;
  }
  .dash-card {
    background: rgba(255,255,255,0.05);
    border: 1px solid rgba(255,255,255,0.12);
    border-radius: 20px; padding: 1.5rem;
  }
  .dash-topbar { display: flex; align-items: center; gap: 8px; margin-bottom: 1.25rem; }
  .dash-dots { display: flex; gap: 5px; }
  .dash-dot { width: 10px; height: 10px; border-radius: 50%; }
  .dash-label { font-size: 12px; color: rgba(255,255,255,0.35); flex: 1; text-align: center; }
  .dash-table { width: 100%; border-collapse: collapse; }
  .dash-table th { font-size: 11px; color: rgba(255,255,255,0.3); text-align: left; padding: 5px 8px; border-bottom: 1px solid rgba(255,255,255,0.07); text-transform: uppercase; letter-spacing: 0.5px; }
  .dash-table td { font-size: 13px; color: rgba(255,255,255,0.75); padding: 8px; border-bottom: 1px solid rgba(255,255,255,0.04); }
  .dash-table tr:last-child td { border-bottom: none; }
  .badge { font-size: 11px; padding: 2px 9px; border-radius: 20px; font-weight: 600; }
  .badge-g { background: rgba(255,107,107,0.15); color: #ff6b6b; }
  .badge-a { background: rgba(245,166,35,0.15); color: #f5a623; }
  .badge-b { background: rgba(212,43,43,0.2); color: #f05555; }
  .mini-bars { display: flex; align-items: flex-end; gap: 5px; height: 48px; margin-top: 1.25rem; padding-top: 1rem; border-top: 1px solid rgba(255,255,255,0.07); }
  .mini-bar { flex: 1; border-radius: 3px 3px 0 0; background: rgba(212,43,43,0.3); }
  .mini-bar.on { background: #d42b2b; }

  /* LOGOS */
  .logos { padding: 2.5rem 4rem; background: #f5f4f4; border-bottom: 1px solid #e8e6e6; text-align: center; }
  .logos p { font-size: 12px; color: #999; margin-bottom: 1.5rem; text-transform: uppercase; letter-spacing: 1.2px; font-weight: 600; }
  .logos-row { display: flex; align-items: center; justify-content: center; gap: 3rem; flex-wrap: wrap; }
  .logo-brand { font-size: 16px; font-weight: 900; color: #bbb; letter-spacing: -0.3px; }

  /* SECTIONS */
  section { padding: 6rem 4rem; }
  .tag { display: inline-block; font-size: 12px; font-weight: 700; letter-spacing: 1.5px; text-transform: uppercase; color: #d42b2b; margin-bottom: 1rem; }
  .sec-title { font-size: 40px; font-weight: 900; color: #1a1a1a; letter-spacing: -1px; line-height: 1.15; margin-bottom: 1rem; }
  .sec-sub { font-size: 17px; color: #4a4545; max-width: 520px; line-height: 1.7; margin-bottom: 3rem; }

  /* FEATURES */
  #caracteristicas { background: #fff; }
  .feat-layout { display: flex; gap: 5rem; align-items: flex-start; max-width: 1100px; margin: 0 auto; }
  .feat-list { display: flex; flex-direction: column; gap: 1rem; flex: 1; }
  .feat-item {
    display: flex; gap: 1rem; padding: 1.25rem;
    border-radius: 14px; cursor: pointer;
    border: 1.5px solid transparent; transition: background 0.2s, border-color 0.2s;
  }
  .feat-item:hover { background: #f5f4f4; }
  .feat-item.active { background: rgba(212,43,43,0.04); border-color: rgba(212,43,43,0.2); }
  .feat-icon { width: 44px; height: 44px; border-radius: 8px; display: flex; align-items: center; justify-content: center; font-size: 22px; flex-shrink: 0; }
  .feat-item h3 { font-size: 16px; font-weight: 700; margin-bottom: 4px; }
  .feat-item p { font-size: 14px; color: #4a4545; line-height: 1.6; }
  .feat-preview {
    flex: 1; background: #1a1a1a; border-radius: 24px;
    padding: 2rem; min-height: 340px;
    display: flex; align-items: center; justify-content: center;
    position: sticky; top: 100px;
  }
  .prev-panel { width: 100%; }
  .prev-title { font-size: 17px; font-weight: 700; color: #fff; margin-bottom: 1.25rem; }
  .prev-row { display: flex; justify-content: space-between; align-items: center; padding: 9px 0; border-bottom: 1px solid rgba(255,255,255,0.07); font-size: 14px; color: rgba(255,255,255,0.65); }
  .prev-row:last-child { border-bottom: none; }
  .prev-val { font-weight: 700; color: #fff; }
  .prev-bars { display: flex; align-items: flex-end; gap: 6px; height: 130px; }
  .prev-bar { flex: 1; border-radius: 3px 3px 0 0; min-height: 10px; }
  .prog-wrap { margin-top: 1rem; }
  .prog-row { display: flex; align-items: center; gap: 10px; margin-bottom: 10px; font-size: 13px; color: rgba(255,255,255,0.6); }
  .prog-bar { flex: 1; height: 6px; background: rgba(255,255,255,0.1); border-radius: 3px; overflow: hidden; }
  .prog-fill { height: 100%; border-radius: 3px; }

  /* HOW IT WORKS */
  #como-funciona { background: #f5f4f4; }
  .steps-header { text-align: center; max-width: 540px; margin: 0 auto 4rem; }
  .steps-header .sec-sub { margin: 0 auto; }
  .steps { display: flex; gap: 2rem; max-width: 1000px; margin: 0 auto; position: relative; }
  .steps::before { content: ''; position: absolute; top: 27px; left: 8%; right: 8%; height: 2px; background: linear-gradient(90deg, #d42b2b, #ff6b6b); z-index: 0; }
  .step { text-align: center; flex: 1; position: relative; z-index: 1; }
  .step-num {
    width: 56px; height: 56px; border-radius: 50%; margin: 0 auto 1.25rem;
    display: flex; align-items: center; justify-content: center;
    font-size: 20px; font-weight: 900; color: #fff;
    border: 3px solid #f5f4f4;
  }
  .step h3 { font-size: 16px; font-weight: 700; margin-bottom: 8px; }
  .step p { font-size: 14px; color: #4a4545; line-height: 1.6; }

  /* PLANS */
  #planes { background: #fff; }
  .plans-header { text-align: center; max-width: 500px; margin: 0 auto 3rem; }
  .plans-header .sec-sub { margin: 0 auto; }
  .plans { display: flex; gap: 1.5rem; max-width: 900px; margin: 0 auto; }
  .plan {
    flex: 1; background: #fff; border: 1.5px solid #e8e6e6;
    border-radius: 22px; padding: 2rem;
    transition: transform 0.2s, box-shadow 0.2s;
  }
  .plan:hover { transform: translateY(-4px); box-shadow: 0 16px 40px rgba(0,0,0,0.08); }
  .plan.popular { background: #1a1a1a; border-color: #1a1a1a; position: relative; }
  .pop-badge {
    position: absolute; top: -13px; left: 50%; transform: translateX(-50%);
    background: #d42b2b; color: #fff;
    font-size: 11px; font-weight: 700; padding: 4px 16px;
    border-radius: 50px; white-space: nowrap;
  }
  .plan-name { font-size: 15px; font-weight: 700; margin-bottom: 4px; color: #1a1a1a; }
  .plan.popular .plan-name { color: rgba(255,255,255,0.55); }
  .plan-price { font-size: 44px; font-weight: 900; letter-spacing: -2px; line-height: 1; margin: 1rem 0 0.25rem; color: #1a1a1a; }
  .plan.popular .plan-price { color: #fff; }
  .plan-per { font-size: 13px; color: #999; margin-bottom: 1.5rem; }
  .plan.popular .plan-per { color: rgba(255,255,255,0.4); }
  .plan-div { height: 1px; background: #e8e6e6; margin: 1.5rem 0; }
  .plan.popular .plan-div { background: rgba(255,255,255,0.1); }
  .plan-feats { list-style: none; display: flex; flex-direction: column; gap: 10px; margin-bottom: 1.75rem; }
  .plan-feats li { display: flex; align-items: center; gap: 10px; font-size: 14px; color: #4a4545; }
  .plan.popular .plan-feats li { color: rgba(255,255,255,0.75); }
  .chk { width: 18px; height: 18px; border-radius: 50%; background: rgba(255,107,107,0.15); display: flex; align-items: center; justify-content: center; font-size: 10px; font-weight: 700; color: #ff6b6b; flex-shrink: 0; }
  .plan-btn {
    width: 100%; padding: 12px; border-radius: 50px;
    font-size: 14px; font-weight: 700; cursor: pointer;
    border: 1.5px solid #d42b2b; background: transparent; color: #d42b2b;
    transition: all 0.2s;
  }
  .plan-btn:hover { background: #d42b2b; color: #fff; }
  .plan.popular .plan-btn { background: #fff; color: #1a1a1a; border-color: #fff; }
  .plan.popular .plan-btn:hover { background: rgba(255,255,255,0.9); }

  /* TESTIMONIALS */
  #testimonios { background: #f5f4f4; }
  .testi-header { text-align: center; max-width: 500px; margin: 0 auto 3.5rem; }
  .testis { display: flex; gap: 1.5rem; max-width: 1000px; margin: 0 auto; }
  .testi {
    flex: 1; background: #fff; border: 1px solid #e8e6e6;
    border-radius: 22px; padding: 1.75rem;
    transition: transform 0.2s;
  }
  .testi:hover { transform: translateY(-3px); }
  .stars { color: #f5a623; font-size: 15px; margin-bottom: 1rem; letter-spacing: 2px; }
  .testi-txt { font-size: 15px; color: #4a4545; line-height: 1.7; font-style: italic; margin-bottom: 1.5rem; }
  .testi-auth { display: flex; align-items: center; gap: 12px; }
  .avatar { width: 42px; height: 42px; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-size: 13px; font-weight: 900; flex-shrink: 0; }
  .auth-name { font-weight: 600; font-size: 14px; }
  .auth-role { font-size: 12px; color: #999; margin-top: 2px; }

  /* FAQ */
  #faq { background: #fff; }
  .faq-header { text-align: center; max-width: 500px; margin: 0 auto 3rem; }
  .faq-wrap { max-width: 680px; margin: 0 auto; }
  .faq-item { border-bottom: 1px solid #e8e6e6; }
  .faq-q {
    width: 100%; background: none; border: none; text-align: left;
    padding: 1.25rem 0; font-size: 16px; font-weight: 600;
    color: #1a1a1a; cursor: pointer;
    display: flex; justify-content: space-between; align-items: center; gap: 1rem;
    font-family: Arial, sans-serif;
  }
  .faq-q:hover { color: #d42b2b; }
  .faq-arr { font-size: 20px; color: #999; transition: transform 0.3s; flex-shrink: 0; }
  .faq-item.open .faq-arr { transform: rotate(45deg); color: #d42b2b; }
  .faq-a { font-size: 15px; color: #4a4545; line-height: 1.7; max-height: 0; overflow: hidden; transition: max-height 0.35s ease, padding 0.3s; }
  .faq-item.open .faq-a { max-height: 200px; padding-bottom: 1.25rem; }

  /* CTA */
  .cta {
    padding: 7rem 4rem; background: #1a1a1a;
    text-align: center; position: relative; overflow: hidden;
  }
  .cta-glow { position: absolute; inset: 0; background: radial-gradient(ellipse 600px 400px at 50% 50%, rgba(212,43,43,0.18) 0%, transparent 70%); pointer-events: none; }
  .cta h2 { font-size: 50px; font-weight: 900; color: #fff; letter-spacing: -1.5px; margin-bottom: 1rem; position: relative; }
  .cta p { font-size: 17px; color: rgba(255,255,255,0.55); margin-bottom: 2.5rem; position: relative; }
  .cta-btns { display: flex; gap: 14px; justify-content: center; position: relative; flex-wrap: wrap; }
  .btn-wh { background: #fff; color: #1a1a1a; border: none; padding: 15px 36px; border-radius: 50px; font-size: 15px; font-weight: 700; cursor: pointer; text-decoration: none; display: inline-block; }
  .btn-wh:hover { background: rgba(255,255,255,0.9); }
  .btn-gh { background: transparent; color: rgba(255,255,255,0.75); border: 1.5px solid rgba(255,255,255,0.2); padding: 15px 36px; border-radius: 50px; font-size: 15px; cursor: pointer; text-decoration: none; display: inline-block; }
  .btn-gh:hover { border-color: rgba(255,255,255,0.6); color: #fff; }

  /* CONTACT */
  #contacto { background: #f5f4f4; }
  .contact-grid { display: flex; gap: 5rem; max-width: 900px; margin: 0 auto; align-items: flex-start; }
  .contact-info { flex: 1; }
  .contact-info > p { font-size: 15px; color: #4a4545; line-height: 1.8; margin-bottom: 2rem; }
  .c-item { display: flex; align-items: center; gap: 12px; margin-bottom: 1rem; font-size: 14px; color: #4a4545; }
  .c-icon { width: 38px; height: 38px; border-radius: 8px; background: #fff; border: 1px solid #e8e6e6; display: flex; align-items: center; justify-content: center; font-size: 17px; flex-shrink: 0; }
  .contact-form { flex: 1; background: #fff; border: 1px solid #e8e6e6; border-radius: 24px; padding: 2.5rem; }
  .form-group { margin-bottom: 1.25rem; }
  .form-group label { display: block; font-size: 13px; font-weight: 600; color: #1a1a1a; margin-bottom: 6px; }
  .form-group input, .form-group textarea, .form-group select {
    width: 100%; padding: 11px 14px;
    border: 1.5px solid #e8e6e6; border-radius: 8px;
    font-size: 14px; color: #1a1a1a; background: #fff;
    outline: none; font-family: Arial, sans-serif;
    transition: border-color 0.2s;
  }
  .form-group input:focus, .form-group textarea:focus, .form-group select:focus { border-color: #d42b2b; }
  .form-group textarea { resize: vertical; min-height: 100px; }
  .form-row { display: flex; gap: 1rem; }
  .form-row .form-group { flex: 1; }
  .form-submit {
    width: 100%; padding: 13px; background: #d42b2b; color: #fff;
    border: none; border-radius: 50px; font-size: 15px; font-weight: 700;
    cursor: pointer; margin-top: 0.5rem; font-family: Arial, sans-serif;
    transition: background 0.2s;
  }
  .form-submit:hover { background: #b81f1f; }

  /* FOOTER */
  footer { background: #1a1a1a; padding: 4rem 4rem 2rem; color: rgba(255,255,255,0.45); }
  .foot-grid { display: flex; gap: 3rem; margin-bottom: 3rem; }
  .foot-brand { flex: 2; }
  .foot-brand .logo { display: block; margin-bottom: 1rem; }
  .foot-brand p { font-size: 14px; line-height: 1.7; max-width: 260px; }
  .foot-col { flex: 1; }
  .foot-col h4 { font-size: 14px; font-weight: 700; color: rgba(255,255,255,0.85); margin-bottom: 1rem; }
  .foot-col a { display: block; font-size: 14px; color: rgba(255,255,255,0.4); text-decoration: none; margin-bottom: 8px; }
  .foot-col a:hover { color: rgba(255,255,255,0.85); }
  .foot-bottom { display: flex; justify-content: space-between; align-items: center; padding-top: 2rem; border-top: 1px solid rgba(255,255,255,0.08); font-size: 13px; flex-wrap: wrap; gap: 1rem; }

  /* CHATBOT */
  #chat-bubble { position: fixed; bottom: 28px; right: 28px; z-index: 9999; display: flex; flex-direction: column; align-items: flex-end; gap: 12px; font-family: Arial, sans-serif; }
  #chat-toggle { width: 58px; height: 58px; border-radius: 50%; background: #d42b2b; border: none; cursor: pointer; display: flex; align-items: center; justify-content: center; box-shadow: 0 6px 24px rgba(212,43,43,0.45); font-size: 26px; flex-shrink: 0; transition: transform 0.2s, background 0.2s; }
  #chat-toggle:hover { transform: scale(1.08); background: #b81f1f; }
  #chat-window { width: 360px; max-height: 520px; background: #fff; border-radius: 20px; box-shadow: 0 20px 60px rgba(0,0,0,0.15); display: flex; flex-direction: column; overflow: hidden; border: 1px solid #e8e6e6; opacity: 0; transform: translateY(16px) scale(0.97); pointer-events: none; transition: opacity 0.25s, transform 0.25s; }
  #chat-window.open { opacity: 1; transform: translateY(0) scale(1); pointer-events: all; }
  .ch-header { background: #1a1a1a; padding: 14px 18px; display: flex; align-items: center; gap: 12px; }
  .ch-av { width: 36px; height: 36px; border-radius: 50%; background: #d42b2b; display: flex; align-items: center; justify-content: center; font-size: 18px; flex-shrink: 0; }
  .ch-info { flex: 1; }
  .ch-name { font-size: 14px; font-weight: 700; color: #fff; }
  .ch-status { font-size: 12px; color: rgba(255,255,255,0.45); display: flex; align-items: center; gap: 5px; }
  .ch-dot { width: 7px; height: 7px; border-radius: 50%; background: #ff6b6b; animation: pulse 2s infinite; }
  .ch-close { background: none; border: none; color: rgba(255,255,255,0.5); font-size: 22px; cursor: pointer; line-height: 1; }
  .ch-close:hover { color: #fff; }
  .ch-msgs { flex: 1; overflow-y: auto; padding: 14px; display: flex; flex-direction: column; gap: 10px; background: #faf9f9; min-height: 260px; max-height: 320px; }
  .msg { display: flex; gap: 8px; align-items: flex-end; }
  .msg.user { flex-direction: row-reverse; }
  .msg-av { width: 28px; height: 28px; border-radius: 50%; background: #d42b2b; display: flex; align-items: center; justify-content: center; font-size: 11px; color: #fff; font-weight: 700; flex-shrink: 0; }
  .msg-bbl { max-width: 78%; padding: 9px 13px; border-radius: 16px; font-size: 14px; line-height: 1.55; color: #1a1a1a; background: #fff; border: 1px solid #e8e6e6; border-bottom-left-radius: 4px; }
  .msg.user .msg-bbl { background: #d42b2b; color: #fff; border: none; border-bottom-right-radius: 4px; border-bottom-left-radius: 16px; }
  .msg-typing .msg-bbl { display: flex; gap: 5px; align-items: center; padding: 12px 16px; }
  .t-dot { width: 7px; height: 7px; border-radius: 50%; background: #999; animation: td 1.2s infinite; }
  .t-dot:nth-child(2) { animation-delay: 0.2s; }
  .t-dot:nth-child(3) { animation-delay: 0.4s; }
  @keyframes td { 0%,80%,100%{transform:scale(1);opacity:.5} 40%{transform:scale(1.3);opacity:1} }
  .ch-suggestions { display: flex; flex-wrap: wrap; gap: 6px; padding: 0 14px 10px; background: #faf9f9; }
  .sug-btn { background: #fff; border: 1px solid #e8e6e6; border-radius: 50px; padding: 5px 12px; font-size: 12px; color: #4a4545; cursor: pointer; font-family: Arial, sans-serif; transition: all 0.2s; }
  .sug-btn:hover { border-color: #d42b2b; color: #d42b2b; }
  .ch-input-area { padding: 10px 12px; border-top: 1px solid #e8e6e6; display: flex; gap: 8px; background: #fff; }
  #ch-input { flex: 1; border: 1.5px solid #e8e6e6; border-radius: 50px; padding: 9px 14px; font-size: 14px; outline: none; color: #1a1a1a; font-family: Arial, sans-serif; background: #faf9f9; transition: border-color 0.2s; }
  #ch-input:focus { border-color: #d42b2b; background: #fff; }
  #ch-send { width: 38px; height: 38px; border-radius: 50%; background: #d42b2b; border: none; cursor: pointer; display: flex; align-items: center; justify-content: center; font-size: 16px; flex-shrink: 0; transition: background 0.2s; }
  #ch-send:hover { background: #b81f1f; }

  /* RESPONSIVE */
  @media (max-width: 900px) {
    nav { padding: 1rem 1.5rem; }
    .nav-links { display: none; }
    .hero { padding: 7rem 1.5rem 4rem; }
    .hero h1 { font-size: 38px; }
    .hero-visual { display: none; }
    section { padding: 4rem 1.5rem; }
    .feat-layout { flex-direction: column; }
    .feat-preview { display: none; }
    .steps { flex-direction: column; }
    .steps::before { display: none; }
    .plans { flex-direction: column; max-width: 380px; margin: 0 auto; }
    .testis { flex-direction: column; }
    .contact-grid { flex-direction: column; gap: 2rem; }
    .foot-grid { flex-wrap: wrap; }
    .foot-brand { flex: 100%; }
    .logos { padding: 2rem 1.5rem; }
    .cta { padding: 5rem 1.5rem; }
    .cta h2 { font-size: 34px; }
    .form-row { flex-direction: column; }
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
  <div class="hero-glow-1"></div>
  <div class="hero-glow-2"></div>
  <div class="hero-content">
    <div class="hero-badge"><span class="badge-dot"></span>Plataforma activa en más de 12 países</div>
    <h1>La base de datos que <em>impulsa</em> tu empresa</h1>
    <p>Centraliza, organiza y analiza toda la información de tu negocio. Sin necesidad de un equipo técnico. Listo en minutos.</p>
    <div class="hero-btns">
      <a href="#contacto" class="btn-red">Comenzar gratis →</a>
      <a href="#como-funciona" class="btn-outline-w">Ver cómo funciona</a>
    </div>
    <div class="hero-stats">
      <div><div class="stat-num">+500</div><div class="stat-label">Empresas activas</div></div>
      <div><div class="stat-num">99.9%</div><div class="stat-label">Disponibilidad</div></div>
      <div><div class="stat-num">3min</div><div class="stat-label">Tiempo de configuración</div></div>
    </div>
  </div>
  <div class="hero-visual">
    <div class="dash-card">
      <div class="dash-topbar">
        <div class="dash-dots">
          <div class="dash-dot" style="background:#ff5f57"></div>
          <div class="dash-dot" style="background:#febc2e"></div>
          <div class="dash-dot" style="background:#28c840"></div>
        </div>
        <div class="dash-label">Panel de control — DataPyme</div>
      </div>
      <table class="dash-table">
        <thead><tr><th>Cliente</th><th>Producto</th><th>Estado</th><th>Total</th></tr></thead>
        <tbody>
          <tr><td>Ferretería Sol</td><td>Inventario Pro</td><td><span class="badge badge-g">Activo</span></td><td>$1,240</td></tr>
          <tr><td>Dist. Andina</td><td>Reportes Plus</td><td><span class="badge badge-a">Pendiente</span></td><td>$890</td></tr>
          <tr><td>Moda Urbana</td><td>Plan Básico</td><td><span class="badge badge-g">Activo</span></td><td>$290</td></tr>
          <tr><td>TechServicios</td><td>Empresarial</td><td><span class="badge badge-b">Nuevo</span></td><td>$2,100</td></tr>
        </tbody>
      </table>
      <div class="mini-bars">
        <div class="mini-bar" style="height:35%"></div>
        <div class="mini-bar" style="height:55%"></div>
        <div class="mini-bar" style="height:45%"></div>
        <div class="mini-bar on" style="height:80%"></div>
        <div class="mini-bar" style="height:65%"></div>
        <div class="mini-bar" style="height:70%"></div>
        <div class="mini-bar" style="height:90%"></div>
        <div class="mini-bar on" style="height:85%"></div>
      </div>
    </div>
  </div>
</section>

<!-- LOGOS -->
<div class="logos">
  <p>Empresas que ya confían en DataPyme</p>
  <div class="logos-row">
    <span class="logo-brand">Ferretería Sol</span>
    <span class="logo-brand">Dist. Andina</span>
    <span class="logo-brand">Moda Urbana</span>
    <span class="logo-brand">TechServ</span>
    <span class="logo-brand">Grupo Merca</span>
    <span class="logo-brand">AgroPlus</span>
  </div>
</div>

<!-- FEATURES -->
<section id="caracteristicas">
  <div class="feat-layout">
    <div>
      <span class="tag">Características</span>
      <h2 class="sec-title">Todo lo que necesitas en un solo lugar</h2>
      <p class="sec-sub">Diseñado para PYMES que quieren crecer sin complicaciones técnicas.</p>
      <div class="feat-list">
        <div class="feat-item active" onclick="setFeat(0,this)">
          <div class="feat-icon" style="background:#fdf0f0">📊</div>
          <div>
            <h3>Reportes automáticos</h3>
            <p>Genera reportes de ventas, inventario y clientes en segundos. Exporta a PDF o Excel con un clic.</p>
          </div>
        </div>
        <div class="feat-item" onclick="setFeat(1,this)">
          <div class="feat-icon" style="background:#FAEEDA">🔒</div>
          <div>
            <h3>Seguridad avanzada</h3>
            <p>Cifrado AES-256, control de accesos por roles y auditoría completa de cambios en tus datos.</p>
          </div>
        </div>
        <div class="feat-item" onclick="setFeat(2,this)">
          <div class="feat-icon" style="background:#E8F8F4">⚡</div>
          <div>
            <h3>Integración con tus apps</h3>
            <p>Conecta con Excel, facturación electrónica, WhatsApp Business y más de 40 aplicaciones.</p>
          </div>
        </div>
      </div>
    </div>
    <div class="feat-preview" id="featPreview"></div>
  </div>
</section>

<!-- HOW IT WORKS -->
<section id="como-funciona">
  <div class="steps-header">
    <span class="tag">Cómo funciona</span>
    <h2 class="sec-title">En 4 pasos, tu empresa organizada</h2>
    <p class="sec-sub">Sin instalar servidores. Sin contratar técnicos. Empieza hoy mismo.</p>
  </div>
  <div class="steps">
    <div class="step">
      <div class="step-num" style="background:linear-gradient(135deg,#d42b2b,#f05555)">1</div>
      <h3>Crea tu cuenta</h3>
      <p>Regístrate en menos de 2 minutos. Solo necesitas tu correo electrónico.</p>
    </div>
    <div class="step">
      <div class="step-num" style="background:linear-gradient(135deg,#f05555,#ff6b6b)">2</div>
      <h3>Importa tus datos</h3>
      <p>Sube tu información desde Excel, CSV o conecta tus sistemas actuales.</p>
    </div>
    <div class="step">
      <div class="step-num" style="background:linear-gradient(135deg,#ff6b6b,#8b1a1a)">3</div>
      <h3>Configura tu panel</h3>
      <p>Personaliza vistas, accesos de usuarios y notificaciones automáticas.</p>
    </div>
    <div class="step">
      <div class="step-num" style="background:linear-gradient(135deg,#2d2d2d,#d42b2b)">4</div>
      <h3>Crece con datos</h3>
      <p>Toma decisiones basadas en reportes en tiempo real. Escala sin límites.</p>
    </div>
  </div>
</section>

<!-- PLANS -->
<section id="planes">
  <div class="plans-header">
    <span class="tag">Planes y precios</span>
    <h2 class="sec-title">Inversión que se paga sola</h2>
    <p class="sec-sub">Sin contratos anuales. Sin sorpresas. Cancela cuando quieras.</p>
  </div>
  <div class="plans">
    <div class="plan">
      <div class="plan-name">Básico</div>
      <div class="plan-price">$29</div>
      <div class="plan-per">por mes · hasta 5 usuarios</div>
      <div class="plan-div"></div>
      <ul class="plan-feats">
        <li><div class="chk">✓</div> 5 usuarios activos</li>
        <li><div class="chk">✓</div> Reportes básicos</li>
        <li><div class="chk">✓</div> Soporte por correo</li>
        <li><div class="chk">✓</div> Backup diario</li>
      </ul>
      <button class="plan-btn" onclick="document.getElementById('contacto').scrollIntoView({behavior:'smooth'})">Comenzar gratis</button>
    </div>
    <div class="plan popular">
      <div class="pop-badge">⭐ Más popular</div>
      <div class="plan-name">Profesional</div>
      <div class="plan-price">$79</div>
      <div class="plan-per">por mes · hasta 20 usuarios</div>
      <div class="plan-div"></div>
      <ul class="plan-feats">
        <li><div class="chk">✓</div> 20 usuarios activos</li>
        <li><div class="chk">✓</div> Reportes avanzados + PDF</li>
        <li><div class="chk">✓</div> Soporte 24/7 prioritario</li>
        <li><div class="chk">✓</div> Integraciones premium</li>
      </ul>
      <button class="plan-btn" onclick="document.getElementById('contacto').scrollIntoView({behavior:'smooth'})">Comenzar gratis</button>
    </div>
    <div class="plan">
      <div class="plan-name">Empresarial</div>
      <div class="plan-price">$199</div>
      <div class="plan-per">por mes · usuarios ilimitados</div>
      <div class="plan-div"></div>
      <ul class="plan-feats">
        <li><div class="chk">✓</div> Usuarios ilimitados</li>
        <li><div class="chk">✓</div> API personalizada</li>
        <li><div class="chk">✓</div> Gerente de cuenta dedicado</li>
        <li><div class="chk">✓</div> Implementación asistida</li>
      </ul>
      <button class="plan-btn" onclick="document.getElementById('contacto').scrollIntoView({behavior:'smooth'})">Hablar con ventas</button>
    </div>
  </div>
</section>

<!-- TESTIMONIALS -->
<section id="testimonios">
  <div class="testi-header">
    <span class="tag">Testimonios</span>
    <h2 class="sec-title">Empresas reales, resultados reales</h2>
  </div>
  <div class="testis">
    <div class="testi">
      <div class="stars">★★★★★</div>
      <p class="testi-txt">"Organizamos todo el inventario de nuestra ferretería en un día. El soporte es excelente y el precio muy accesible."</p>
      <div class="testi-auth">
        <div class="avatar" style="background:#fdf0f0;color:#c42525">MR</div>
        <div><div class="auth-name">María Rodríguez</div><div class="auth-role">Gerente · Ferretería La Unión</div></div>
      </div>
    </div>
    <div class="testi">
      <div class="stars">★★★★★</div>
      <p class="testi-txt">"Los reportes automáticos nos ahorraron más de 10 horas semanales. Hoy tomamos decisiones con datos reales."</p>
      <div class="testi-auth">
        <div class="avatar" style="background:#fdf0f0;color:#8b1a1a">CL</div>
        <div><div class="auth-name">Carlos López</div><div class="auth-role">Director · Distribuidora Andina</div></div>
      </div>
    </div>
    <div class="testi">
      <div class="stars">★★★★★</div>
      <p class="testi-txt">"Fácil de implementar sin un técnico. Nuestro equipo lo aprendió a usar en una tarde. La mejor inversión del año."</p>
      <div class="testi-auth">
        <div class="avatar" style="background:#fdf0f0;color:#8b1a1a">AP</div>
        <div><div class="auth-name">Ana Pérez</div><div class="auth-role">Fundadora · Consultora APC</div></div>
      </div>
    </div>
  </div>
</section>

<!-- FAQ -->
<section id="faq">
  <div class="faq-header">
    <span class="tag">FAQ</span>
    <h2 class="sec-title">Preguntas frecuentes</h2>
  </div>
  <div class="faq-wrap">
    <div class="faq-item">
      <button class="faq-q" onclick="toggleFaq(this)">¿Necesito conocimientos técnicos para usar DataPyme? <span class="faq-arr">+</span></button>
      <div class="faq-a">No. DataPyme está diseñado para que cualquier persona pueda usarlo sin experiencia técnica. La interfaz es intuitiva y ofrecemos tutoriales en video. También tienes soporte disponible para resolver cualquier duda.</div>
    </div>
    <div class="faq-item">
      <button class="faq-q" onclick="toggleFaq(this)">¿Puedo importar mis datos existentes desde Excel? <span class="faq-arr">+</span></button>
      <div class="faq-a">Sí, puedes importar archivos Excel, CSV y Google Sheets de forma directa. También ofrecemos migración asistida gratuita para los planes Profesional y Empresarial.</div>
    </div>
    <div class="faq-item">
      <button class="faq-q" onclick="toggleFaq(this)">¿Mis datos están seguros? <span class="faq-arr">+</span></button>
      <div class="faq-a">Absolutamente. Utilizamos cifrado AES-256, backups automáticos cada hora, control de acceso por roles y monitoreo 24/7. Tus datos nunca se comparten con terceros.</div>
    </div>
    <div class="faq-item">
      <button class="faq-q" onclick="toggleFaq(this)">¿Puedo cancelar en cualquier momento? <span class="faq-arr">+</span></button>
      <div class="faq-a">Sí, sin penalizaciones ni contratos de permanencia. Puedes cancelar desde tu panel cuando quieras y exportar todos tus datos.</div>
    </div>
    <div class="faq-item">
      <button class="faq-q" onclick="toggleFaq(this)">¿Qué pasa si necesito más usuarios? <span class="faq-arr">+</span></button>
      <div class="faq-a">Puedes cambiar de plan en cualquier momento desde tu panel. El cambio es inmediato y el cobro se prorratea. Contáctanos si necesitas un plan personalizado.</div>
    </div>
  </div>
</section>

<!-- CTA -->
<div class="cta">
  <div class="cta-glow"></div>
  <h2>Empieza hoy, gratis por 14 días</h2>
  <p>Sin tarjeta de crédito. Sin contratos. Sin complicaciones.</p>
  <div class="cta-btns">
    <a href="#contacto" class="btn-wh">Crear cuenta gratis →</a>
    <a href="#planes" class="btn-gh">Ver planes y precios</a>
  </div>
</div>

<!-- CONTACT -->
<section id="contacto">
  <div class="contact-grid">
    <div class="contact-info">
      <span class="tag">Contacto</span>
      <h2 class="sec-title">Hablemos de tu empresa</h2>
      <p>¿Tienes preguntas o quieres una demo personalizada? Nuestro equipo responde en menos de 2 horas hábiles.</p>
      <div class="c-item"><div class="c-icon">📧</div> hola@datapyme.com</div>
      <div class="c-item"><div class="c-icon">📞</div> +57 (1) 234-5678</div>
      <div class="c-item"><div class="c-icon">💬</div> Chat en vivo · Lun–Vie 8am–8pm</div>
      <div class="c-item"><div class="c-icon">📍</div> Bogotá, Colombia · Atención internacional</div>
    </div>
    <form class="contact-form" onsubmit="submitForm(event)">
      <div class="form-row">
        <div class="form-group"><label>Nombre</label><input type="text" placeholder="Tu nombre" required></div>
        <div class="form-group"><label>Empresa</label><input type="text" placeholder="Tu empresa" required></div>
      </div>
      <div class="form-group"><label>Correo electrónico</label><input type="email" placeholder="tu@empresa.com" required></div>
      <div class="form-group">
        <label>¿Qué necesitas?</label>
        <select>
          <option>Demo gratuita del producto</option>
          <option>Información sobre planes</option>
          <option>Soporte técnico</option>
          <option>Plan personalizado</option>
        </select>
      </div>
      <div class="form-group"><label>Mensaje (opcional)</label><textarea placeholder="Cuéntanos sobre tu empresa..."></textarea></div>
      <button type="submit" class="form-submit" id="submitBtn">Enviar mensaje →</button>
    </form>
  </div>
</section>

<!-- FOOTER -->
<footer>
  <div class="foot-grid">
    <div class="foot-brand">
      <a href="#" class="logo">Data<span>Pyme</span></a>
      <p>La plataforma de base de datos diseñada para que las PYMES de América Latina crezcan con la fuerza de sus datos.</p>
    </div>
    <div class="foot-col">
      <h4>Producto</h4>
      <a href="#caracteristicas">Características</a>
      <a href="#planes">Planes</a>
      <a href="#como-funciona">Cómo funciona</a>
      <a href="#">Novedades</a>
    </div>
    <div class="foot-col">
      <h4>Empresa</h4>
      <a href="#">Sobre nosotros</a>
      <a href="#">Blog</a>
      <a href="#">Casos de éxito</a>
      <a href="#contacto">Contacto</a>
    </div>
    <div class="foot-col">
      <h4>Legal</h4>
      <a href="#">Privacidad</a>
      <a href="#">Términos de uso</a>
      <a href="#">Seguridad</a>
      <a href="#">Cookies</a>
    </div>
  </div>
  <div class="foot-bottom">
    <p>© 2025 DataPyme · Todos los derechos reservados</p>
    <p>Hecho con ♥ para las PYMES de América Latina</p>
  </div>
</footer>

<!-- CHATBOT -->
<div id="chat-bubble">
  <div id="chat-window">
    <div class="ch-header">
      <div class="ch-av">🤖</div>
      <div class="ch-info">
        <div class="ch-name">Asistente DataPyme</div>
        <div class="ch-status"><span class="ch-dot"></span>En línea ahora</div>
      </div>
      <button class="ch-close" onclick="toggleChat()">×</button>
    </div>
    <div class="ch-msgs" id="chMsgs"></div>
    <div class="ch-suggestions" id="chSugs">
      <button class="sug-btn" onclick="sendSug('¿Qué planes tienen?')">💳 ¿Qué planes tienen?</button>
      <button class="sug-btn" onclick="sendSug('¿Cómo funciona DataPyme?')">⚡ ¿Cómo funciona?</button>
      <button class="sug-btn" onclick="sendSug('¿Tienen prueba gratis?')">🎁 ¿Prueba gratis?</button>
    </div>
    <div class="ch-input-area">
      <input type="text" id="ch-input" placeholder="Escribe tu pregunta..." onkeydown="if(event.key==='Enter')sendMsg()">
      <button id="ch-send" onclick="sendMsg()">&#9658;</button>
    </div>
  </div>
  <button id="chat-toggle" onclick="toggleChat()" title="Chat de soporte">💬</button>
</div>

<script>
  // Nav scroll
  window.addEventListener('scroll', function() {
    document.getElementById('navbar').classList.toggle('scrolled', window.scrollY > 20);
  });

  // Feature previews
  var previews = [
    '<div class="prev-panel"><div class="prev-title">Ventas del mes — Reporte automático</div>' +
    '<div class="prev-bars">' +
    [40,60,45,75,55,80,95,70,85,90,65,100].map(function(h,i){
      return '<div class="prev-bar" style="height:'+h+'%;background:'+(i===11?'#ff6b6b':'rgba(212,43,43,0.4)')+'"></div>';
    }).join('') +
    '</div>' +
    '<div class="prev-row" style="margin-top:1rem"><span>Total mes</span><span class="prev-val">$124,500</span></div>' +
    '<div class="prev-row"><span>vs mes anterior</span><span class="prev-val" style="color:#ff6b6b">+18.4%</span></div></div>',

    '<div class="prev-panel"><div class="prev-title">Seguridad y permisos</div>' +
    '<div class="prev-row"><span>Cifrado</span><span class="prev-val" style="color:#ff6b6b">AES-256 ✓</span></div>' +
    '<div class="prev-row"><span>Autenticación 2FA</span><span class="prev-val" style="color:#ff6b6b">Activa ✓</span></div>' +
    '<div class="prev-row"><span>Accesos de usuarios</span><span class="prev-val">3 roles activos</span></div>' +
    '<div class="prev-row"><span>Último acceso</span><span class="prev-val">Hoy 10:42am</span></div>' +
    '<div class="prev-row"><span>Intentos fallidos</span><span class="prev-val" style="color:#ff6b6b">0</span></div></div>',

    '<div class="prev-panel"><div class="prev-title">Integraciones activas</div>' +
    '<div class="prev-row"><span>📊 Excel / Google Sheets</span><span class="prev-val" style="color:#ff6b6b">Conectado</span></div>' +
    '<div class="prev-row"><span>🧾 Facturación electrónica</span><span class="prev-val" style="color:#ff6b6b">Conectado</span></div>' +
    '<div class="prev-row"><span>💬 WhatsApp Business</span><span class="prev-val" style="color:#ff6b6b">Conectado</span></div>' +
    '<div class="prev-row"><span>📦 Shopify</span><span class="prev-val" style="color:#f5a623">Disponible</span></div></div>'
  ];

  function setFeat(idx, el) {
    var items = document.querySelectorAll('.feat-item');
    for (var i = 0; i < items.length; i++) items[i].classList.remove('active');
    el.classList.add('active');
    document.getElementById('featPreview').innerHTML = previews[idx];
  }
  setFeat(0, document.querySelector('.feat-item'));

  // FAQ
  function toggleFaq(btn) {
    var item = btn.parentElement;
    var isOpen = item.classList.contains('open');
    var all = document.querySelectorAll('.faq-item');
    for (var i = 0; i < all.length; i++) all[i].classList.remove('open');
    if (!isOpen) item.classList.add('open');
  }

  // Form
  function submitForm(e) {
    e.preventDefault();
    var btn = document.getElementById('submitBtn');
    btn.textContent = '✓ Mensaje enviado — Te contactaremos pronto';
    btn.style.background = '#8b1a1a';
    btn.disabled = true;
  }

  // Chatbot
  var chatOpen = false;
  var chatHistory = [];
  var SYSTEM = 'Eres el asistente virtual de DataPyme, una plataforma de base de datos para PYMES. Responde en español, de forma amigable y concisa (máximo 3 oraciones). Planes: Básico $29/mes (5 usuarios), Profesional $79/mes (20 usuarios), Empresarial $199/mes (ilimitado). Prueba gratis 14 días sin tarjeta. Si quieren contratar, invítalos al formulario de contacto o al +57 (1) 234-5678.';

  function toggleChat() {
    chatOpen = !chatOpen;
    document.getElementById('chat-window').classList.toggle('open', chatOpen);
    document.getElementById('chat-toggle').textContent = chatOpen ? '✕' : '💬';
    if (chatOpen && chatHistory.length === 0) {
      addMsg('bot', '¡Hola! 👋 Soy el asistente de DataPyme. ¿En qué puedo ayudarte hoy?');
    }
    if (chatOpen) setTimeout(function(){ document.getElementById('ch-input').focus(); }, 300);
  }

  function addMsg(role, text) {
    var msgs = document.getElementById('chMsgs');
    var div = document.createElement('div');
    div.className = 'msg ' + (role === 'user' ? 'user' : 'bot');
    div.innerHTML = role === 'user'
      ? '<div class="msg-av">Tú</div><div class="msg-bbl">' + text + '</div>'
      : '<div class="msg-av">🤖</div><div class="msg-bbl">' + text + '</div>';
    msgs.appendChild(div);
    msgs.scrollTop = msgs.scrollHeight;
  }

  function addTyping() {
    var msgs = document.getElementById('chMsgs');
    var div = document.createElement('div');
    div.className = 'msg bot msg-typing'; div.id = 'typing';
    div.innerHTML = '<div class="msg-av">🤖</div><div class="msg-bbl"><div class="t-dot"></div><div class="t-dot"></div><div class="t-dot"></div></div>';
    msgs.appendChild(div); msgs.scrollTop = msgs.scrollHeight;
  }

  function removeTyping() { var t = document.getElementById('typing'); if(t) t.remove(); }

  function sendSug(text) {
    document.getElementById('chSugs').style.display = 'none';
    document.getElementById('ch-input').value = text;
    sendMsg();
  }

  async function sendMsg() {
    var input = document.getElementById('ch-input');
    var text = input.value.trim();
    if (!text) return;
    input.value = '';
    addMsg('user', text);
    chatHistory.push({ role: 'user', content: text });
    addTyping();
    input.disabled = true;
    try {
      var res = await fetch('https://api.anthropic.com/v1/messages', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ model: 'claude-sonnet-4-20250514', max_tokens: 300, system: SYSTEM, messages: chatHistory })
      });
      var data = await res.json();
      var reply = (data.content && data.content[0] && data.content[0].text) ? data.content[0].text : 'Lo siento, hubo un error. Intenta de nuevo.';
      removeTyping(); addMsg('bot', reply);
      chatHistory.push({ role: 'assistant', content: reply });
    } catch(err) {
      removeTyping(); addMsg('bot', 'Hubo un problema de conexión. Escríbenos a hola@datapyme.com 📧');
    }
    input.disabled = false; input.focus();
  }
</script>
</body>
</html>