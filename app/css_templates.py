# =========================
# CSS (First resume Layout)
# =========================
CSS_STYLE = """
@page {
  size: A4;
  margin: 35px;
}

:root {
  --primary-blue: #1f3a8a;
  --accent-orange: #f59e0b;
  --text-dark: #1f2937;
  --text-muted: #6b7280;
  --border-light: #e5e7eb;
}

body {
  font-family: Arial, Helvetica, sans-serif;
  color: var(--text-dark);
  line-height: 1.55;
}

.header {
  text-align: center;
  margin-bottom: 24px;
}

h1 {
  margin: 0;
  color: var(--primary-blue);
}

.meta {
  font-size: 12px;
  color: var(--text-muted);
}

.section {
  margin-top: 26px;
}

.section-title {
  font-size: 18px;
  font-weight: bold;
  color: var(--primary-blue);
  border-bottom: 2px solid var(--border-light);
  margin-bottom: 10px;
}

.summary {
  font-size: 14px;
}

ul {
  padding-left: 18px;
}

li {
  margin-bottom: 6px;
}

.skills span {
  font-size: 13px;
  font-weight: bold;
  margin-right: 12px;
}

/* ======================
   Experience Timeline
====================== */
.experience-item {
  display: flex;
  position: relative;
  margin-bottom: 24px;
}

.exp-left {
  width: 140px;
  font-size: 12px;
  color: var(--text-muted);
  text-align: right;
  padding-right: 15px;
  position: relative;
}

.exp-left::before {
  content: "";
  position: absolute;
  top: 0;
  right: -7px;
  width: 12px;
  height: 12px;
  border-radius: 50%;
  background: var(--primary-blue);
}

.exp-left::after {
  content: "";
  position: absolute;
  top: 12px;
  right: -1px;
  width: 2px;
  height: calc(100% - 12px);
  background: var(--border-light);
}

.exp-right {
  flex: 1;
  padding-left: 20px;
}

.exp-right h3 {
  margin: 0;
  font-size: 15px;
}

.company {
  color: var(--accent-orange);
  font-weight: bold;
  font-size: 14px;
}"""