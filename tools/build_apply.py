#!/usr/bin/env python3
"""상담 신청서만 담은 별도 페이지(apply/index.html)를 index.html에서 생성합니다."""
import os
import re

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src_path = os.path.join(BASE, "index.html")
src = open(src_path, encoding="utf-8").read()

# 1) 공통 <style> 블록
m = re.search(r"<style>(.*?)</style>", src, re.S)
style = m.group(1)

# 2) 상담 신청 섹션
start = src.index('<section class="section section--cream" id="apply">')
end = src.index("</section>", start) + len("</section>")
apply_html = src[start:end]

# 3) 폼 스크립트
sm = re.search(r"<script>\s*/\* 상담 신청서.*?</script>", src, re.S)
form_script = sm.group(0)

# 4) 섹션 안의 앵커 링크는 별도 페이지 안에서도 그대로 동작하도록 유지
apply_html = apply_html.replace('id="apply"', 'id="apply"')

EXTRA_CSS = """
  /* 신청서 전용 페이지 */
  body.apply-page{background:var(--cream);}
  .apply-topbar{
    background:#fff;border-bottom:1px solid var(--line);position:sticky;top:0;z-index:20;
  }
  .apply-topbar .wrap{
    display:flex;align-items:center;justify-content:space-between;gap:12px;
    padding:14px 0;
  }
  .apply-brand{display:flex;align-items:center;gap:10px;text-decoration:none;color:var(--ink);font-weight:800;letter-spacing:-.02em;}
  .apply-brand .dot{width:28px;height:28px;border-radius:50%;background:var(--coral);color:#fff;display:grid;place-items:center;font-size:15px;}
  .apply-back{font-size:14px;color:var(--muted);text-decoration:none;}
  .apply-back:hover{color:var(--coral-dark);}
  .apply-page .section{padding-top:clamp(34px,5vw,54px);padding-bottom:clamp(40px,6vw,64px);}
  .apply-page .apply-grid{grid-template-columns:1fr;max-width:640px;margin:0 auto;}
  .apply-page .apply-copy{text-align:left;}
  .apply-page .apply-copy h2{font-size:clamp(23px,3.4vw,30px);}
  .apply-page .apply-steps{display:none;}
  .apply-page .apply-privacy{font-size:12.5px;}
  .apply-page .form-card{margin-top:22px;}
  .apply-foot{text-align:center;font-size:12.5px;color:var(--muted);padding:26px 0 40px;}
  .apply-foot a{color:var(--muted);}
"""

page = f"""<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>상담 신청 | 도담도담산후도우미</title>
<meta name="description" content="도담도담산후도우미 상담 신청서. 이름·연락처·출산 예정일과 상세 주소를 남겨 주시면 확인 후 24시간 내 연락드립니다. 서울 강남·서초·송파·강동·하남.">
<meta name="robots" content="index,follow">
<link rel="canonical" href="https://id7979a-kim.github.io/dodam-landing/apply/">
<meta property="og:title" content="상담 신청 | 도담도담산후도우미">
<meta property="og:description" content="이름·연락처·출산 예정일과 상세 주소를 남겨 주시면 확인 후 24시간 내 연락드립니다.">
<style>
{style}
{EXTRA_CSS}
</style>
</head>
<body class="apply-page" id="top">
<header class="apply-topbar">
  <div class="wrap">
    <a class="apply-brand" href="../"><span class="dot" aria-hidden="true">도</span>도담도담산후도우미</a>
    <a class="apply-back" href="tel:010-4604-7727">전화 상담 010-4604-7727</a>
  </div>
</header>

<main id="main">
{apply_html}
</main>

<p class="apply-foot">
  도담도담산후도우미 · <a href="../">홈페이지로 돌아가기</a>
</p>

{form_script}
</body>
</html>
"""

out_dir = os.path.join(BASE, "apply")
os.makedirs(out_dir, exist_ok=True)
open(os.path.join(out_dir, "index.html"), "w", encoding="utf-8").write(page)
print("wrote apply/index.html", len(page), "bytes")
