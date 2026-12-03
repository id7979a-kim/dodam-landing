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

  /* 신청서 상단 핵심 안내 */
  .apply-hero{background:linear-gradient(180deg,#fff 0%,var(--cream) 100%);padding:clamp(24px,4vw,40px) 0 clamp(4px,1vw,10px);}
  .apply-hero .wrap{max-width:640px;}
  .apply-hero h1{font-size:clamp(23px,3.8vw,31px);line-height:1.36;letter-spacing:-.03em;margin-top:10px;}
  .apply-points{list-style:none;padding:0;margin:16px 0 0;display:grid;gap:9px;}
  .apply-points li{position:relative;padding-left:24px;font-size:14.5px;line-height:1.65;color:var(--ink);word-break:keep-all;}
  .apply-points li::before{content:"";position:absolute;left:6px;top:8px;width:8px;height:8px;border-radius:50%;background:var(--coral);}
  .apply-points strong{font-weight:800;}
  .apply-lead{margin-top:14px;font-size:14.5px;line-height:1.75;color:var(--muted);word-break:keep-all;}
  .apply-sms{margin-top:16px;font-size:14.5px;font-weight:700;color:var(--ink);}
  .apply-sms a{color:var(--coral-dark);text-decoration:none;border-bottom:1px solid rgba(0,0,0,.12);}
  .apply-area{margin-top:8px;font-size:13px;color:var(--muted);letter-spacing:.01em;}
  .apply-photos{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:20px;}
  .apply-photos img{width:100%;height:110px;object-fit:cover;border-radius:14px;display:block;background:#eee;}
  .apply-cert{margin:20px 0 0;}
  .apply-cert img{width:100%;height:auto;display:block;border-radius:16px;border:1px solid var(--line);background:#fff;}
"""

APPLY_HERO = """
<section class="apply-hero">
  <div class="wrap">
    <span class="eyebrow">도담도담산후도우미</span>
    <h1>강남·서초·송파·강동·하남<br>산후도우미, <span class="hl">문자로</span> 상담하세요</h1>
    <p class="apply-lead">안녕하세요, 도담도담산후도우미 강남서초지사입니다.<br>산후조리원 퇴소 후 산후도우미, 아직 고민 중이세요?</p>
    <ul class="apply-points">
      <li>보건복지부 사회서비스 <strong>품질인증</strong> 획득 (전국 1,342곳 중 9곳)</li>
      <li>홈캠·백일상·<strong>유축기 대여 가능</strong></li>
      <li>정부지원 <strong>바우처</strong> 신청 가능 — 출산 예정일 40일 전부터 출산 후 60일까지</li>
      <li>전원 한국인 관리사 · <strong>지정·프리미엄</strong> 관리사 선택 가능</li>
    </ul>
    <figure class="apply-cert">
      <img src="./img/quality-cert.jpg" alt="보건복지부 사회서비스 품질인증기관 인증패와 인증서 — 도담도담산후도우미" loading="lazy" width="1080" height="1292">
    </figure>
    <p class="apply-lead">상담은 문자로 편하게 주세요. 이름·연락처·출산 예정일만 보내 주시면 확인 후 24시간 내 연락드립니다.</p>
    <p class="apply-sms">문자 상담 <a href="sms:010-4604-7727">010-4604-7727</a> · 전화 상담 <a href="tel:010-4604-7727">바로 걸기</a></p>
    <p class="apply-area">서울 강남·서초·송파·강동·하남</p>
  </div>
</section>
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
{APPLY_HERO}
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
