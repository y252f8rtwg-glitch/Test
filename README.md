<!DOCTYPE html>
<html lang="cs">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Rozcestník — Ceny paliv MB</title>
  <style>
    :root {
      --bg: #080711;
      --panel: #121122;
      --line: rgba(255, 255, 255, 0.12);
      --text: #f3f5ff;
      --muted: #9fa6c7;
      --accent: #78faae;
      --cyan: #00f0ff;
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      min-height: 100vh;
      font-family: system-ui, -apple-system, sans-serif;
      background: radial-gradient(circle at 20% 0%, rgba(120, 250, 174, 0.14), transparent 40%), var(--bg);
      color: var(--text);
      padding: 20px;
    }
    .wrap { max-width: 720px; margin: 0 auto; display: grid; gap: 12px; }
    h1 { margin: 0; font-size: 22px; }
    .sub { margin: 0; color: var(--muted); font-size: 13px; }
    .card {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 12px;
      padding: 16px;
      border-radius: 14px;
      background: var(--panel);
      border: 1px solid var(--line);
      color: var(--text);
      text-decoration: none;
      font-weight: 700;
    }
    .card:hover { border-color: var(--accent); }
    .tag { font-size: 12px; color: var(--cyan); font-weight: 600; }
  </style>
</head>
<body>
  <main class="wrap">
    <h1>Rozcestník</h1>
    <p class="sub">Rychlé odkazy v rámci repozitáře Test</p>
    <a class="card" href="../">
      <span>⛽ Ceny paliv MB v2.10.5</span>
      <span class="tag">../</span>
    </a>
    <a class="card" href="../#garage">
      <span>🚗 Garáž &amp; rozjezd</span>
      <span class="tag">../#garage</span>
    </a>
  </main>
</body>
</html>