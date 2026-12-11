# -*- coding: utf-8 -*-
import re

with open("/Users/sg/Project/SNA/subnote/chapter15_subnote.html", "r", encoding="utf-8") as f:
    tpl = f.read()

head_part = tpl.split("<body>")[0]
tail_part = "  <!-- Image Modal -->" + tpl.split("  <!-- Image Modal -->", 1)[1]


def build_html(title, subtitle, breadcrumb_ch, breadcrumb_label, prev_href, prev_label, next_href, next_label,
               nav_items, hero_tags, hero_ko, hero_en, authors_html, main_html, output_path):
    head = re.sub(r"<title>.*?</title>", f"<title>{title}</title>", head_part, count=1)
    nav_html = "\n".join(
        f'      <a href="#{nid}" class="nav-item{" active" if i == 0 else ""}"><i data-lucide="{icon}"></i> {label}</a>'
        for i, (nid, icon, label) in enumerate(nav_items)
    )
    tags_html = "\n".join(f'          <span class="hero-tag {cls}">{txt}</span>' for cls, txt in hero_tags)
    next_header_btn = (
        f'<a href="{next_href}" class="action-btn"><i data-lucide="arrow-right"></i> {next_label}</a>'
        if next_href else
        '<a href="../index.html" class="action-btn"><i data-lucide="home"></i> 연구 포털</a>'
    )
    next_footer_btn = (
        f'<a href="{next_href}" class="action-btn primary"><i data-lucide="arrow-right"></i> {next_label}</a>'
        if next_href else
        '<a href="../index.html" class="action-btn primary"><i data-lucide="home"></i> SNA 연구 포털로 돌아가기</a>'
    )

    body = f"""<body>

  <div class="progress-bar-container"><div class="progress-bar" id="progress-bar"></div></div>

  <!-- SIDEBAR NAVIGATION -->
  <aside id="sidebar">
    <div class="sidebar-header">
      <div class="brand-badge"><i data-lucide="network"></i> SNA Academic Sub-Note</div>
      <div class="sidebar-title">재난관리연구방법론</div>
      <div class="sidebar-subtitle">{subtitle}</div>
    </div>

    <div class="sidebar-search">
      <div class="search-input-wrapper">
        <i data-lucide="search"></i>
        <input type="text" id="searchInput" class="search-input" placeholder="본문 키워드 필터링...">
      </div>
    </div>

    <nav class="sidebar-nav" id="sidebarNav">
      <div class="nav-group-title">목차 (Table of Contents)</div>
{nav_html}
    </nav>

    <div class="sidebar-footer">
      <button class="theme-toggle-btn" id="theme-toggle"><i data-lucide="moon" id="theme-icon"></i> 테마 전환</button>
      <a href="../index.html" class="action-btn" title="연구 포털로 이동"><i data-lucide="home"></i> 포털</a>
    </div>
  </aside>

  <!-- MAIN WRAPPER -->
  <div id="main-wrapper">
    <header class="top-header">
      <div style="display:flex; align-items:center; gap:0.75rem;">
        <button class="mobile-menu-btn" id="mobileMenuBtn"><i data-lucide="menu"></i></button>
        <div class="breadcrumb">
          <a href="../index.html">SNA 교재</a>
          <i data-lucide="chevron-right" style="width:14px;height:14px;"></i>
          <span>{breadcrumb_ch}</span>
          <i data-lucide="chevron-right" style="width:14px;height:14px;"></i>
          <span style="color:var(--text-main); font-weight:600;">{breadcrumb_label}</span>
        </div>
      </div>

      <div class="header-actions">
        <a href="{prev_href}" class="action-btn"><i data-lucide="arrow-left"></i> {prev_label}</a>
        {next_header_btn}
      </div>
    </header>

    <div class="content-container">
      <!-- CHAPTER HERO -->
      <section class="chapter-hero">
        <div class="hero-meta-row">
{tags_html}
        </div>
        <h1 class="hero-title-ko">{hero_ko}</h1>
        <div class="hero-title-en">{hero_en}</div>
        <div class="author-card">
{authors_html}
        </div>
      </section>

      <main id="mainContent">
{main_html}
        <!-- FOOTER NAV -->
        <div style="display:flex; justify-content:space-between; align-items:center; margin-top:3.5rem; padding-top:2rem; border-top:1px solid var(--border-color); flex-wrap:wrap; gap:1rem;">
          <a href="{prev_href}" class="action-btn"><i data-lucide="arrow-left"></i> {prev_label}</a>
          {next_footer_btn}
        </div>
      </main>
    </div>
  </div>

"""
    full_html = head + body + tail_part
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(full_html)
    print(f"Generated {output_path} ({len(full_html)} bytes)")


# ==============================================================================
# CHAPTER 12 HTML
# ==============================================================================
ch12_main = r"""
        <!-- SECTION 1 -->
        <section id="sec-01" class="content-section">
          <div class="section-header">
            <div class="section-num">01</div>
            <h2 class="section-title">서론 및 ABC 어린이집 화재 참사 맥락 (pp. 177–182)</h2>
          </div>

          <div class="info-card">
            <div class="card-title"><i data-lucide="flame"></i> 2009년 에르모시요 ABC 어린이집 화재와 애도 네트워크</div>
            <ul style="padding-left:1.25rem; line-height:1.8;">
              <li><strong>사건 개요</strong>: 2009년 6월 5일 멕시코 소노라주 에르모시요(Hermosillo)의 민관 위탁 보육시설 ABC 어린이집에서 인접 주정부 창고 화재가 번져 <strong>영유아 49명이 사망</strong>하고 <strong>100명 이상이 부상</strong>을 입은 대형 인재(human-caused disaster)가 발생함.</li>
              <li><strong>문제의식</strong>: 사회적 지지가 트라우마를 완화한다는 통념과 달리, <strong>추모(memorialization)와 사회정의(social justice)</strong>를 위해 결성된 피해자 네트워크는 자원 제공과 동시에 <strong>고통의 기억을 반복적으로 상기(reminders of pain)</strong>시키는 양면성을 지님.</li>
              <li><strong>분석 초점</strong>: 화재 후 20~23개월(Time 2) 시점의 피해 부모·양육자(n = 204)를 대상으로 <strong>명명된 집단 소속(Named Groups 1–4)</strong>과 <strong>실제 상호작용 기반 Girvan–Newman 군집(Clusters A–E)</strong>별 PTSD 및 우울(PHQ-9) 분포를 실증 분석함.</li>
            </ul>
          </div>
        </section>

        <!-- SECTION 2 -->
        <section id="sec-02" class="content-section">
          <div class="section-header">
            <div class="section-num">02</div>
            <h2 class="section-title">표본 설계 및 아동 피해별 정신건강 분포 (Tables 12.1–12.3)</h2>
          </div>

          <div class="figure-container">
            <img src="image-65.png" alt="Table 12.1 Interviewees by Child Status" class="figure-img" onclick="openModal(this.src)">
            <div class="figure-caption"><strong>Table 12.1 (원문 p. 183)</strong> 화재 이후 아동 피해 상태별 면접 대상자 구성 (총 n = 204: 부상 120명[59%], 사망 84명[41%]).</div>
          </div>

          <div class="figure-container">
            <img src="image-66.png" alt="Table 12.2 Number of PTSD Symptoms by Child Outcome" class="figure-img" onclick="openModal(this.src)">
            <div class="figure-caption"><strong>Table 12.2 (원문 p. 185)</strong> 아동 피해 결과별 부모·양육자의 PTSD 증상 개수 분포 (사망 아동 유가족의 12–17개 고심각도 비율 32% vs 부상 23%).</div>
          </div>

          <div class="figure-container">
            <img src="image-67.png" alt="Table 12.3 Depression Score by Child Outcome" class="figure-img" onclick="openModal(this.src)">
            <div class="figure-caption"><strong>Table 12.3 (원문 p. 185)</strong> 아동 피해 결과별 PHQ-9 우울 점수 분포 (사망 아동 유가족의 10–19점 비율 37% vs 부상 23%; 최고 관측점 25점).</div>
          </div>
        </section>

        <!-- SECTION 3 -->
        <section id="sec-03" class="content-section">
          <div class="section-header">
            <div class="section-num">03</div>
            <h2 class="section-title">명명된 집단 소속별 PTSD·우울 (Tables 12.4–12.5)</h2>
          </div>

          <div class="alert-box info">
            <div class="alert-icon"><i data-lucide="users" style="color:var(--accent-primary);"></i></div>
            <div class="alert-content">
              <strong class="alert-title">핵심 관찰: 4개 피해자 집단 소속자가 비소속자(n = 125)보다 PTSD·우울이 높음</strong>
              • PTSD 평균은 Group 1(9.3), Group 2(10.1), Group 3(10.5), Group 4(9.0) 모두 <strong>비소속자(7.8)보다 높음</strong>.<br/>
              • 우울 평균도 Group 2(10.6), Group 1(9.3), Group 3(7.9)이 비소속자(6.2)보다 높음(Group 4는 5.0).<br/>
              • <strong>Group 3</strong>에서는 남성 PTSD 평균(<strong>11.8</strong>)이 여성(9.7)을 상회하는 특이 성별 패턴이 나타남.
            </div>
          </div>

          <div class="figure-container">
            <img src="image-68.png" alt="Table 12.4 Posttraumatic Stress by Named Group Membership" class="figure-img" onclick="openModal(this.src)">
            <div class="figure-caption"><strong>Table 12.4 (원문 p. 186)</strong> 명명된 집단 소속별 외상후 스트레스(PTSD) 평균 및 성별 비교.</div>
          </div>

          <div class="figure-container">
            <img src="image-69.png" alt="Table 12.5 Depression by Named Group Membership" class="figure-img" onclick="openModal(this.src)">
            <div class="figure-caption"><strong>Table 12.5 (원문 p. 186)</strong> 명명된 집단 소속별 PHQ-9 우울 평균 및 성별 비교.</div>
          </div>
        </section>

        <!-- SECTION 4 -->
        <section id="sec-04" class="content-section">
          <div class="section-header">
            <div class="section-num">04</div>
            <h2 class="section-title">ABC 전체 네트워크 및 Girvan–Newman 군집 분석 (Fig. 12.1, Tables 12.6–12.7)</h2>
          </div>

          <div class="figure-container">
            <img src="image-70.png" alt="Figure 12.1 ABC Network at Time 2" class="figure-img" onclick="openModal(this.src)">
            <div class="figure-caption"><strong>FIGURE 12.1 (원문 p. 187)</strong> 화재 후 20~23개월(Time 2) ABC 전체 네트워크 — 4개 연결 군집(대형 2, 소형 2: Clusters A–D)과 좌측 고립자·단절 쌍(Cluster E).</div>
          </div>

          <div class="figure-container">
            <img src="image-71.png" alt="Table 12.6 PTSD by Network Cluster" class="figure-img" style="max-width:680px;" onclick="openModal(this.src)">
            <div class="figure-caption"><strong>Table 12.6 (원문 p. 188)</strong> Girvan–Newman 네트워크 군집별 평균 PTSD 증상 수 (Cluster D 최고 11.7 / 남성 12.3 vs Cluster E 최저 6.9).</div>
          </div>

          <div class="figure-container">
            <img src="image-72.png" alt="Table 12.7 Depression by Network Cluster" class="figure-img" style="max-width:680px;" onclick="openModal(this.src)">
            <div class="figure-caption"><strong>Table 12.7 (원문 p. 188)</strong> Girvan–Newman 네트워크 군집별 평균 우울 점수 (Cluster D 최고 10.8 / 남성 11.3 vs Cluster E 최저 5.0).</div>
          </div>

          <div class="alert-box warning">
            <div class="alert-icon"><i data-lucide="alert-triangle" style="color:var(--accent-amber);"></i></div>
            <div class="alert-content">
              <strong class="alert-title">사회적 선택(Social Selection) vs 사회적 인과(Social Causation)</strong>
              핵심 군집 <strong>Cluster D</strong>에서 극심한 PTSD(11.7)·우울(10.8)이 집중되고 고립군 <strong>Cluster E</strong>가 가장 낮은 증상(6.9 / 5.0)을 보인 것은, ① 증상이 심각한 피해자들이 정의·추모 집단을 선택해 결집한 결과인지(사회적 선택), ② 집단 활동이 고통을 반복 상기시켜 증상을 유지시킨 것인지(사회적 인과), 또는 양자 모두인지 향후 종단 검증이 필요함.
            </div>
          </div>
        </section>

        <!-- SECTION 5 -->
        <section id="sec-05" class="content-section">
          <div class="section-header">
            <div class="section-num">05</div>
            <h2 class="section-title">향후 함의 및 원문 각주 (pp. 189–191)</h2>
          </div>

          <div class="info-card">
            <div class="card-title"><i data-lucide="compass"></i> 온라인 애도 네트워크와 WHO 비약물적 트라우마 돌봄</div>
            <ul style="padding-left:1.25rem; line-height:1.8;">
              <li><strong>SNS 기반 간접 소통</strong>: 피해자 집단들은 매월 5일 Facebook에 <em>"sin justicia(정의 없이)"</em> 게시물을 올리며 연대를 확장함. 온라인 애도 네트워크가 보호 요인인지 스트레스 유지 요인인지 후속 연구가 요구됨.</li>
              <li><strong>WHO 프로토콜 기여</strong>: WHO는 급성 외상 스트레스에 벤조디아제핀 같은 항불안제 사용을 지양하고 긍정적 대처·사회적 지지 강화를 권고하며, SNA는 이러한 비약물적 중재 설계에 핵심 근거를 제공함.</li>
            </ul>
          </div>

          <div class="footnotes-card">
            <h4 style="color:var(--text-main); margin-bottom:0.75rem; font-size:0.95rem;"><i data-lucide="bookmark"></i> 원문 각주 정밀 해설 (Footnotes 1~2)</h4>
            <ol>
              <li>공중보건·역학 목적의 PTSD는 훈련된 비임상 면접자(lay interviewers)가 표준 임상 면접 프로토콜로 평가·진단함.</li>
              <li>화재가 낮잠(siesta) 시간대에 발생해 일부 부모가 조기 귀가시켰고 출석 기록이 전소되어 정확한 재실 아동 수는 파악 불가함.</li>
            </ol>
          </div>
        </section>

        <!-- SECTION 6 -->
        <section id="sec-06" class="content-section">
          <div class="section-header">
            <div class="section-num">06</div>
            <h2 class="section-title">박사학위 논문 선행연구 9단계 종합 정리</h2>
          </div>
          <div class="table-container">
            <table>
              <thead><tr><th style="width:70px; text-align:center;">순서</th><th style="width:160px;">단계</th><th>Chapter 12 핵심 내용 매핑</th></tr></thead>
              <tbody>
                <tr><td style="text-align:center; font-weight:700;">1</td><td><strong>연구배경</strong></td><td>2009년 에르모시요 ABC 어린이집 화재(49명 사망, 100+ 부상) 이후 추모·정의 운동 네트워크와 장기 정신건강의 관계 규명 필요.</td></tr>
                <tr><td style="text-align:center; font-weight:700;">2</td><td><strong>이론적 개념</strong></td><td>애도, PTSD, 우울(PHQ-9), 사회적 지지의 양면성(자원 vs 고통 상기), 사회적 선택 대 사회적 인과, 다차원적 네트워크 성과·의미구성.</td></tr>
                <tr><td style="text-align:center; font-weight:700;">3</td><td><strong>연구목적</strong></td><td>화재 20~23개월 후 명명된 집단 소속과 Girvan–Newman 네트워크 군집별 PTSD·우울 증상 분포 실증 분석.</td></tr>
                <tr><td style="text-align:center; font-weight:700;">4</td><td><strong>연구방법</strong></td><td>NIH-NIMH Time 2 대면 면접(n = 204: 부상 120, 사망 84), PTSD(0–17), PHQ-9(0–27), 명명 집단(1–4 vs 비소속 125), 전체 네트워크·Girvan–Newman 군집(A–E).</td></tr>
                <tr><td style="text-align:center; font-weight:700;">5</td><td><strong>연구결과</strong></td><td>사망 유가족 고심각도 PTSD 32%(부상 23%). Cluster D 최고치(PTSD 11.7, 남성 12.3; 우울 10.8, 남성 11.3), 고립군 Cluster E 최저치(6.9 / 5.0).</td></tr>
                <tr><td style="text-align:center; font-weight:700;">6</td><td><strong>핵심 발견</strong></td><td>추모·정의 네트워크 핵심 군집에 오히려 심각한 증상이 집중되며, 자기보고 소속보다 실제 상호작용 군집이 위험 분포를 정밀 포착함.</td></tr>
                <tr><td style="text-align:center; font-weight:700;">7</td><td><strong>연구의 한계</strong></td><td>Time 2 단면 분포 분석으로 사회적 선택/인과 방향 미확정, 온라인(Facebook) 네트워크 정량 미포함.</td></tr>
                <tr><td style="text-align:center; font-weight:700;">8</td><td><strong>이론적 시사점</strong></td><td>사회적 연결의 일방향 보호 가정을 넘어 추모·정의 의미구성 네트워크의 양면성을 다중 관점에서 평가해야 함을 입증.</td></tr>
                <tr><td style="text-align:center; font-weight:700;">9</td><td><strong>후속연구 시사점</strong></td><td>종단 SNA로 선택/인과 분리 검증, SNS 추모 네트워크 효과 분석, WHO 비약물 돌봄과 결합한 군집 맞춤형 KPI·Q방법론 확장.</td></tr>
              </tbody>
            </table>
          </div>
        </section>

        <!-- SECTION 7 -->
        <section id="sec-07" class="content-section">
          <div class="section-header">
            <div class="section-num">07</div>
            <h2 class="section-title">현장 적용 KPI 및 주관성 연구(Q방법론) 확장</h2>
          </div>

          <div class="mermaid-container">
            <div class="mermaid">
flowchart LR
    P1["1단계: 예방<br/>WHO 비약물 프로토콜<br/>피해 명단 연계 훈련"] --> P2["2단계: 대비<br/>사망·부상·양육자 분류<br/>초기 고위험 선별"]
    P2 --> P3["3단계: 대응<br/>군집별(Cluster D) 케어<br/>재트라우마 완화 지원"]
    P3 --> P4["4단계: 복구<br/>고립군(Cluster E) 추적<br/>SNS 기일 안전·Q환류"]
            </div>
          </div>

          <h3 class="sub-section-title">현장 맞춤형 KPI (재난심리·피해자지원 고유 70% / 유관기관 협업 30%)</h3>
          <div class="table-container">
            <table>
              <thead><tr><th>분류</th><th>단계</th><th>가중치</th><th>핵심 성과지표 (KPI)</th><th>판단 근거 (Ch.12 매핑)</th><th>법적 근거</th></tr></thead>
              <tbody>
                <tr><td><strong>고유</strong></td><td>예방</td><td style="text-align:center;">15%</td><td><strong>WHO 비약물·PHQ-9/PTSD 선별 프로토콜 최신화율</strong></td><td>Ch.12 §3·§5 (각주 1, WHO 벤조디아제핀 지양)</td><td>재난안전법 제66조의2</td></tr>
                <tr><td><strong>협업</strong></td><td>예방</td><td style="text-align:center;">10%</td><td><strong>기록 소실 대비 다기관 피해자 신원·가족 매칭 훈련율</strong></td><td>Ch.12 각주 2 &amp; Table 12.1 (출석기록 전소 교훈)</td><td>재난안전법 제66조</td></tr>
                <tr><td><strong>고유</strong></td><td>대비</td><td style="text-align:center;">20%</td><td><strong>사망·부상·친인척 양육자별 고위험군 조기 분류율</strong></td><td>Ch.12 Tables 12.1–12.3 (사망 유가족 PTSD 32%)</td><td>재해구호법 제4조의2</td></tr>
                <tr><td><strong>고유</strong></td><td>대응</td><td style="text-align:center;">20%</td><td><strong>네트워크 군집 기반 고위험군(남성 포함) 집중 케어율</strong></td><td>Ch.12 Fig. 12.1, Tables 12.6–12.7 (Cluster D 남성 12.3)</td><td>정신건강복지법 제15조의2</td></tr>
                <tr><td><strong>협업</strong></td><td>대응</td><td style="text-align:center;">10%</td><td><strong>피해자 자조·옹호 모임 재트라우마 완화 합동 지원 건수</strong></td><td>Ch.12 Tables 12.4–12.5 (고통 상기물 완화)</td><td>재난안전법 제66조의2</td></tr>
                <tr><td><strong>고유</strong></td><td>복구</td><td style="text-align:center;">15%</td><td><strong>고립 피해자(Cluster E) 비침습 안부 및 2년+ 종단 추적률</strong></td><td>Ch.12 Fig. 12.1, Tables 12.6–12.7 (Cluster E 자율성)</td><td>재해구호법 제4조의2</td></tr>
                <tr><td><strong>협업</strong></td><td>복구</td><td style="text-align:center;">10%</td><td><strong>온라인 추모·SNS 커뮤니티(기일 게시) 심리 안전 연계율</strong></td><td>Ch.12 §5 (매월 5일 Facebook 추모 사례)</td><td>정신건강복지법 제15조의2</td></tr>
              </tbody>
            </table>
          </div>

          <div class="info-card">
            <div class="card-title"><i data-lucide="users"></i> 주관성 연구(Q방법론) 36개 진술문 및 4대 예상 유형 (상세는 chapter12-subnote.md 참조)</div>
            <div style="font-size:0.88rem; line-height:1.75;">
              <strong>유형 1: 정의 추구·집단 연대형</strong> — 추모·진상규명 네트워크의 사회적 의미구성을 최우선시.<br/>
              <strong>유형 2: 일상 보호·자율적 거리두기형</strong> — Cluster E처럼 과도한 집단 노출과 고통 상기를 피하고 일상 회복 선호.<br/>
              <strong>유형 3: 맞춤형·비약물 전문 중재 중시형</strong> — 사망/부상·성별·군집 특성에 따른 차별화된 WHO 기반 개입 강조.<br/>
              <strong>유형 4: 디지털 애도·장기 추적 균형형</strong> — SNS 추모의 양면성 관리 및 2년 이상 장기 추적 체계 요구.
            </div>
          </div>
        </section>
"""

build_html(
    title="재난관리연구방법론 | Chapter 12. 애도, 재난 후 사회적 네트워크 및 정신건강",
    subtitle="Chapter 12 정밀 학술 분석",
    breadcrumb_ch="Chapter 12",
    breadcrumb_label="애도·네트워크와 정신건강",
    prev_href="chapter11_subnote.html",
    prev_label="이전: Ch.11 캔터베리",
    next_href="chapter13_subnote.html",
    next_label="다음: Ch.13 목축 네트워크",
    nav_items=[
        ("sec-01", "flame", "1. 서론 및 ABC 화재 맥락"),
        ("sec-02", "bar-chart-2", "2. 표본 및 피해별 분포 (T12.1–3)"),
        ("sec-03", "users", "3. 명명 집단별 분석 (T12.4–5)"),
        ("sec-04", "share-2", "4. 전체 네트워크·군집 (F12.1, T12.6–7)"),
        ("sec-05", "bookmark", "5. 향후 함의 및 원문 각주"),
        ("sec-06", "file-text", "6. 박사학위 선행연구 9단계"),
        ("sec-07", "shield-alert", "7. 현장 적용 KPI 및 Q방법론"),
    ],
    hero_tags=[
        ("tag-chapter", "Chapter 12"),
        ("tag-category", "멕시코 ABC 어린이집 화재"),
        ("tag-academic", "애도 · PTSD · Girvan–Newman 군집"),
    ],
    hero_ko="애도, 재난 후 사회적 네트워크 및 정신건강",
    hero_en="Bereavement, Postdisaster Social Networks, and Mental Health",
    authors_html="""          <div class="author-item"><i data-lucide="user"></i><span><strong>Maria A. Rangel, Eric C. Jones, Arthur D. Murphy</strong></span></div>
          <div class="author-item"><i data-lucide="book"></i><span>Elsevier (2015), pp. 177–191 | NIH-NIMH R21MH090703</span></div>""",
    main_html=ch12_main,
    output_path="/Users/sg/Project/SNA/subnote/chapter12_subnote.html",
)


# ==============================================================================
# CHAPTER 13 HTML
# ==============================================================================
ch13_main = r"""
        <!-- SECTION 1 -->
        <section id="sec-01" class="content-section">
          <div class="section-header">
            <div class="section-num">01</div>
            <h2 class="section-title">서론 및 이론적 배경: 위험 관리 대 인간 경력 (pp. 193–196)</h2>
          </div>

          <div class="info-card">
            <div class="card-title"><i data-lucide="compass"></i> 가축 이전의 역설과 Goldschmidt의 '인간 경력(Human Career)'</div>
            <ul style="padding-left:1.25rem; line-height:1.8;">
              <li><strong>기존 통념의 한계</strong>: 아프리카 목축 사회의 가축 이전(livestock transfers)은 재난·위험 관리의 사회적 보험으로 여겨졌으나, 실증 연구들은 빈곤 가구의 장기 가축 떼 재건에 실패함을 보고함.</li>
              <li><strong>핵심 이론 틀</strong>: 가축 이전은 단순한 공리적 보험이 아니라 <strong>총체적 사회적 사실(total social facts)</strong>이며, 목축민이 공동체 가치 속에서 사회적 명성(prestige)을 추구하는 <strong>'인간 경력(Human Career, Goldschmidt, 1990)'</strong>의 전략적 선택임.</li>
              <li><strong>생존 임계치(Viability Threshold)</strong>: 일정 규모 이상의 부유 가구는 자연 번식으로 위험을 완충하지만, 임계치 미만의 빈곤 가구는 <strong>처분권(right of disposal)</strong> 없이 <strong>용익권(usufruct rights)</strong>만 이전받으므로 장기적으로 자립하지 못하고 탈락함.</li>
            </ul>
          </div>
        </section>

        <!-- SECTION 2 -->
        <section id="sec-02" class="content-section">
          <div class="section-header">
            <div class="section-num">02</div>
            <h2 class="section-title">카메룬 극북부 3개 풀베 공동체 설계 (Table 13.1)</h2>
          </div>

          <div class="figure-container">
            <img src="image-73.png" alt="Table 13.1 Characteristics of the Three Communities" class="figure-img" onclick="openModal(this.src)">
            <div class="figure-caption"><strong>Table 13.1 (원문 p. 197)</strong> 카메룬 극북부 3개 풀베 공동체 특성 (2000–2001): 도시 근교 WB(6가구, 642두), 농목 복합 WL(16가구, 306두), 이동 목축 WE(8가구 중 6가구 상세분석, 789두).</div>
          </div>
        </section>

        <!-- SECTION 3 -->
        <section id="sec-03" class="content-section">
          <div class="section-header">
            <div class="section-num">03</div>
            <h2 class="section-title">가축 이전 유형 및 10년 종단 추적 결과 (Tables 13.2–13.3)</h2>
          </div>

          <div class="figure-container">
            <img src="image-74.png" alt="Table 13.2 Number of Livestock Transfers by Category" class="figure-img" onclick="openModal(this.src)">
            <div class="figure-caption"><strong>Table 13.2 (원문 p. 200)</strong> 3개 공동체 유형별 가축 이전 두수 (총 1,261두: 장기 위탁 80%[1,013두], 상호 대여 13%[170두], 증여 4%[51두], 단기 대여 2%[27두]; χ² = 170.76, df = 6, p &lt; .0001).</div>
          </div>

          <div class="figure-container">
            <img src="image-75.png" alt="Table 13.3 Transfers Received, Herd Size, and Consumers per Household" class="figure-img" onclick="openModal(this.src)">
            <div class="figure-caption"><strong>Table 13.3 (원문 p. 202)</strong> 가구별 수혜 이전·보유 규모·TLU/ACE 및 10년 후(2010년) 소멸 가구(<code>+</code> 표시: WL5+, WL16+, WE2+, WE6+, WE1+).</div>
          </div>

          <div class="alert-box warning">
            <div class="alert-icon"><i data-lucide="alert-triangle" style="color:var(--accent-amber);"></i></div>
            <div class="alert-content">
              <strong class="alert-title">10년 추적의 핵심 반전: 대규모 위탁을 받은 빈곤 가구 4곳이 끝내 소멸함</strong>
              2000–2001년 당시 대규모 장기 위탁·대여로 단기 생계(TLU/ACE)를 유지했던 <code>WL5+</code>, <code>WE2+</code>, <code>WE6+</code>, <code>WE1+</code> 가구가 10년 뒤 모두 가축 떼를 상실했습니다. 이는 <strong>시스템 전체의 회복력(resilience)과 개별 빈곤 가구의 존속이 분리</strong>될 수 있음을 보여줍니다.
            </div>
          </div>
        </section>

        <!-- SECTION 4 -->
        <section id="sec-04" class="content-section">
          <div class="section-header">
            <div class="section-num">04</div>
            <h2 class="section-title">논의 및 결론: 제도 중첩과 전체론적 접근 (pp. 204–207)</h2>
          </div>

          <div class="info-card">
            <div class="card-title"><i data-lucide="layers"></i> 3대 핵심 논의</div>
            <ul style="padding-left:1.25rem; line-height:1.8;">
              <li><strong><em>Nannganaaye</em>와 방목 위탁의 중첩</strong>: 문헌의 이분법과 달리 두 제도는 형태·기능이 중첩되며, 방목 계약 가구가 상호 대여망에서 배제되지 않고 후원-피후원(patron–client) 관계로 작동함. 단, 양쪽 모두 처분권이 아닌 <strong>용익권 중심</strong>임.</li>
              <li><strong>부유 목축민의 전략적 선택</strong>: 지도자 지위보다 <strong>부(wealth)</strong>가 핵심이었으며, 부유 가구는 자신의 가축 축적과 인간 경력을 저해하지 않는 선에서 빈곤 가구를 지원하고 실질적 교환은 부유층끼리 수행함.</li>
              <li><strong>전체론적(Holistic) 접근</strong>: 물질적 가축 이전만 떼어내어 보면 한계가 드러나므로, 문화 공동체 내 개인의 사회적 관계 전반을 포괄해 재난 적응을 연구해야 함.</li>
            </ul>
          </div>
        </section>

        <!-- SECTION 5 -->
        <section id="sec-05" class="content-section">
          <div class="section-header">
            <div class="section-num">05</div>
            <h2 class="section-title">박사학위 논문 선행연구 9단계 종합 정리</h2>
          </div>
          <div class="table-container">
            <table>
              <thead><tr><th style="width:70px; text-align:center;">순서</th><th style="width:160px;">단계</th><th>Chapter 13 핵심 내용 매핑</th></tr></thead>
              <tbody>
                <tr><td style="text-align:center; font-weight:700;">1</td><td><strong>연구배경</strong></td><td>목축 사회 가축 이전의 사회적 보험 통념과 빈곤 가구 장기 재건 실패라는 실증 모순 해명 필요.</td></tr>
                <tr><td style="text-align:center; font-weight:700;">2</td><td><strong>이론적 개념</strong></td><td>총체적 사회적 사실, 생존 임계치, 용익권 대 처분권, 인간 경력(Goldschmidt), 다차원적 네트워크 성과·평가.</td></tr>
                <tr><td style="text-align:center; font-weight:700;">3</td><td><strong>연구목적</strong></td><td>카메룬 극북부 3개 풀베 공동체의 가축 이전 네트워크와 10년 존속 결과를 통해 위험 관리의 작동 범위와 동기 규명.</td></tr>
                <tr><td style="text-align:center; font-weight:700;">4</td><td><strong>연구방법</strong></td><td>3개 공동체 28개 목축 가구(1,261두 이전) 2000–2001년 전수 조사 + 2010년 10년 종단 추적, χ² 검정 및 TLU/ACE 분석.</td></tr>
                <tr><td style="text-align:center; font-weight:700;">5</td><td><strong>연구결과</strong></td><td>장기 위탁 80%(1,013두), 상호 대여 13%(χ²=170.76, p&lt;.0001). 10년 후 소멸 5가구 중 4가구가 대규모 위탁 수혜 가구.</td></tr>
                <tr><td style="text-align:center; font-weight:700;">6</td><td><strong>핵심 발견</strong></td><td>용익권 중심 이전은 단기 생계만 완충할 뿐 임계치 돌파에 실패하며, 부유 행위자는 인간 경력(가축 축적·명성)에 따라 전략적 선택.</td></tr>
                <tr><td style="text-align:center; font-weight:700;">7</td><td><strong>연구의 한계</strong></td><td>28개 목축 가구 소표본 민족지 설계로 통계적 일반화 제약, 비물질적 관계망의 정량 데이터 부재.</td></tr>
                <tr><td style="text-align:center; font-weight:700;">8</td><td><strong>이론적 시사점</strong></td><td>시스템 회복력과 개별 취약 가구 탈락의 분리 평가 필요성, 공리적 보험을 넘어선 인간 경력·의미구성 관점 정립.</td></tr>
                <tr><td style="text-align:center; font-weight:700;">9</td><td><strong>후속연구 시사점</strong></td><td>다층 전체론적 네트워크 분석 및 처분권(자본) 기반 농축산 재난 복구 KPI·Q방법론 실증 모델 확장.</td></tr>
              </tbody>
            </table>
          </div>
        </section>

        <!-- SECTION 6 -->
        <section id="sec-06" class="content-section">
          <div class="section-header">
            <div class="section-num">06</div>
            <h2 class="section-title">현장 적용 KPI 및 주관성 연구(Q방법론) 확장</h2>
          </div>

          <div class="mermaid-container">
            <div class="mermaid">
flowchart LR
    P1["1단계: 예방<br/>생존 임계치 사전 진단<br/>입지별 상부상조 지도화"] --> P2["2단계: 대비<br/>표준 위탁계약 보급<br/>권리·의무 명문화"]
    P2 --> P3["3단계: 대응<br/>7일 내 긴급 생계완충<br/>선도-영세 상생 매칭"]
    P3 --> P4["4단계: 복구<br/>처분권 기반 자본재건<br/>5~10년 개별 존속 추적"]
            </div>
          </div>

          <h3 class="sub-section-title">현장 맞춤형 KPI (농축산재난팀 고유 70% / 농·축협 협업 30%)</h3>
          <div class="table-container">
            <table>
              <thead><tr><th>분류</th><th>단계</th><th>가중치</th><th>핵심 성과지표 (KPI)</th><th>판단 근거 (Ch.13 매핑)</th><th>법적 근거</th></tr></thead>
              <tbody>
                <tr><td><strong>고유</strong></td><td>예방</td><td style="text-align:center;">15%</td><td><strong>농가별 생존 임계치 미만 영세 농가 사전 진단 DB 구축률</strong></td><td>Ch.13 Tables 13.1 &amp; 13.3 (TLU/ACE 임계치)</td><td>농어업재해대책법 제4조</td></tr>
                <tr><td><strong>협업</strong></td><td>예방</td><td style="text-align:center;">10%</td><td><strong>입지 유형별(도시근교·농복합·전업) 상부상조 네트워크 지도화율</strong></td><td>Ch.13 Tables 13.1–13.2 (χ²=170.76, p&lt;.0001)</td><td>재난안전법 제66조</td></tr>
                <tr><td><strong>고유</strong></td><td>대비</td><td style="text-align:center;">15%</td><td><strong>가축·장비 위탁 표준계약(용익권·재건조건 명문화) 보급률</strong></td><td>Ch.13 §5 (용익권 편중·제도 중첩 교훈)</td><td>농어업재해대책법 제5조</td></tr>
                <tr><td><strong>고유</strong></td><td>대응</td><td style="text-align:center;">20%</td><td><strong>피해 영세 농가 7일 이내 긴급 생계안정비 지급 완료율</strong></td><td>Ch.13 Table 13.3 (단기 생계 완충 기능)</td><td>가축전염병 예방법 제49조</td></tr>
                <tr><td><strong>협업</strong></td><td>대응</td><td style="text-align:center;">10%</td><td><strong>선도-영세 농가 간 공정 상생 위탁 매칭 건수</strong></td><td>Ch.13 §5 (Human Career·명성 인센티브)</td><td>농어업재해대책법 제4조</td></tr>
                <tr><td><strong>고유</strong></td><td>복구</td><td style="text-align:center;">20%</td><td><strong>처분권(완전 소유권) 기반 생산자본 재건·임계치 돌파 비율</strong></td><td>Ch.13 Table 13.3 (+ 소멸 5가구 교훈)</td><td>가축전염병 예방법 제48조</td></tr>
                <tr><td><strong>협업</strong></td><td>복구</td><td style="text-align:center;">10%</td><td><strong>시스템·개별 분리 평가 기반 피해 농가 3~10년 존속률</strong></td><td>Ch.13 §5 (시스템 회복력 vs 개별 탈락)</td><td>재난안전법 제66조</td></tr>
              </tbody>
            </table>
          </div>

          <div class="info-card">
            <div class="card-title"><i data-lucide="users"></i> 주관성 연구(Q방법론) 36개 진술문 및 4대 예상 유형 (상세는 chapter13-subnote.md 참조)</div>
            <div style="font-size:0.88rem; line-height:1.75;">
              <strong>유형 1: 자본 재건·임계치 돌파 중시형</strong> — 단기 생계비보다 처분권 기반 입식·자본 축적 지원 최우선.<br/>
              <strong>유형 2: 공동체 도덕경제·상생 파트너십형</strong> — 선도 농가의 명성·인간 경력 동기를 공적 인센티브로 전환.<br/>
              <strong>유형 3: 개별 농가 장기 존속 감시형</strong> — 시스템 회복력 착시를 경계하고 5~10년 개별 농가 탈락 방지 강조.<br/>
              <strong>유형 4: 입지 맞춤형·다층 네트워크 지원형</strong> — 도시근교·농복합·전업 지역별 구조 차이에 맞춘 차등 지원 요구.
            </div>
          </div>
        </section>
"""

build_html(
    title="재난관리연구방법론 | Chapter 13. 위험 관리, 가축 이전 및 목축 네트워크",
    subtitle="Chapter 13 정밀 학술 분석",
    breadcrumb_ch="Chapter 13",
    breadcrumb_label="위험 관리와 목축 네트워크",
    prev_href="chapter12_subnote.html",
    prev_label="이전: Ch.12 ABC 화재",
    next_href="chapter14_subnote.html",
    next_label="다음: Ch.14 피지 사적 이전",
    nav_items=[
        ("sec-01", "compass", "1. 서론 및 인간 경력 이론"),
        ("sec-02", "map-pin", "2. 3개 풀베 공동체 (T13.1)"),
        ("sec-03", "bar-chart-3", "3. 가축 이전·10년 추적 (T13.2–3)"),
        ("sec-04", "layers", "4. 논의 및 전체론적 결론"),
        ("sec-05", "file-text", "5. 박사학위 선행연구 9단계"),
        ("sec-06", "shield-alert", "6. 현장 적용 KPI 및 Q방법론"),
    ],
    hero_tags=[
        ("tag-chapter", "Chapter 13"),
        ("tag-category", "카메룬 극북부 풀베 목축민"),
        ("tag-academic", "가축 이전 · 생존 임계치 · 인간 경력"),
    ],
    hero_ko="위험 관리, 가축 이전 및 목축 네트워크",
    hero_en="Risk Management, Livestock Transfers, and Pastoral Networks",
    authors_html="""          <div class="author-item"><i data-lucide="user"></i><span><strong>Mark Moritz</strong> (The Ohio State University)</span></div>
          <div class="author-item"><i data-lucide="book"></i><span>Elsevier (2015), pp. 193–207 | 2000–2001 &amp; 2010 10년 종단 추적</span></div>""",
    main_html=ch13_main,
    output_path="/Users/sg/Project/SNA/subnote/chapter13_subnote.html",
)


# ==============================================================================
# CHAPTER 14 HTML
# ==============================================================================
ch14_main = r"""
        <!-- SECTION 1 -->
        <section id="sec-01" class="content-section">
          <div class="section-header">
            <div class="section-num">01</div>
            <h2 class="section-title">서론 및 피지 사이클론 아미 맥락 (Table 14.1, pp. 209–214)</h2>
          </div>

          <div class="info-card">
            <div class="card-title"><i data-lucide="wind"></i> 공변 재난 충격 이후 개별 건강 충격에 대한 사적 이전의 두 축</div>
            <ul style="padding-left:1.25rem; line-height:1.8;">
              <li><strong>재난 및 표본</strong>: 2003년 1월 피지 사이클론 아미(Cyclone Ami) 발생 약 2년 후, Cakaudrove 주 <strong>43개 마을 879개 원주민 가구</strong>(주택 피해 545가구[62%], 비피해 334가구[38%])를 조사함.</li>
              <li><strong>피지 친족 구조</strong>: <em>Vanua</em>(부족 연합) → <em>Yavusa</em>(씨족) → <em>Mataqali</em>(공유지 소유 친족, 전국 토지의 83%) → <em>Tokatoka</em>(소친족/확대가족), 그리고 카바(kava) 의례 기반의 강한 집단 상호부조 문화.</li>
              <li><strong>핵심 비교</strong>: ① 개별 가구 간 <strong>네트워크 기반 이전(Network-based)</strong> vs ② 친족·마을·종교·사회단체와의 <strong>집단 기반 이전(Group-based)</strong>이 재난 피해 여부에 따라 어떻게 다르게 작동하는지 검증.</li>
            </ul>
          </div>

          <div class="figure-container">
            <img src="image-76.png" alt="Table 14.1 Household Means and SD" class="figure-img" style="max-width:680px;" onclick="openModal(this.src)">
            <div class="figure-caption"><strong>Table 14.1 (원문 p. 212)</strong> 충격(주택 파손 62%, 가구주 질병 13%, 전체 질병 27%) 및 가구 특성 기술통계 (n = 879).</div>
          </div>
        </section>

        <!-- SECTION 2 -->
        <section id="sec-02" class="content-section">
          <div class="section-header">
            <div class="section-num">02</div>
            <h2 class="section-title">네트워크 기반 대 집단 기반 사적 이전 실태 (Table 14.2)</h2>
          </div>

          <div class="figure-container">
            <img src="image-77.png" alt="Table 14.2 Household Annual Private Transfers" class="figure-img" onclick="openModal(this.src)">
            <div class="figure-caption"><strong>Table 14.2 (원문 p. 215)</strong> 연간 사적 이전 실태 — 네트워크 기반 순이전 F$+183 (수령 F$607, 지급 F$425) vs 집단 기반 순이전 F$−1,483 (수령 F$294, 지급 F$1,777).</div>
          </div>
        </section>

        <!-- SECTION 3 -->
        <section id="sec-03" class="content-section">
          <div class="section-header">
            <div class="section-num">03</div>
            <h2 class="section-title">추정 모형(Eq. 14.1) 및 계량경제 실증 결과 (Tables 14.3–14.5, 14.A1)</h2>
          </div>

          <div class="figure-container">
            <img src="image-78.png" alt="Equation 14.1" class="figure-img" style="max-width:520px;" onclick="openModal(this.src)">
            <div class="figure-caption"><strong>Equation (14.1) (원문 p. 216)</strong> 마을 고정효과(V) 포함 OLS 추정 모형: $$y_i = \alpha h_i + \beta s_i + \eta X_i + V + e_i$$</div>
          </div>

          <div class="figure-container">
            <img src="image-79.png" alt="Table 14.3 Whose Illness" class="figure-img" onclick="openModal(this.src)">
            <div class="figure-caption"><strong>Table 14.3 (원문 p. 217)</strong> 총 순이전 추정 — 비피해 가구의 <strong>가구주 질병 시에만 +F$591**</strong> 유의 (피해 가구는 +F$113 비유의).</div>
          </div>

          <div class="figure-container">
            <img src="image-80.png" alt="Table 14.4 Network vs Group Received and Given" class="figure-img" onclick="openModal(this.src)">
            <div class="figure-caption"><strong>Table 14.4 (원문 p. 218)</strong> 수령·지급 분해 — 비피해 가구주 질병 시 <strong>집단 지급 −F$543* 감소</strong>; 주택 파손 시 <strong>집단 수령 −F$123*** 감소</strong>(호혜성 효과).</div>
          </div>

          <div class="figure-container">
            <img src="image-81.png" alt="Table 14.5 Disaggregated Networks and Groups" class="figure-img" onclick="openModal(this.src)">
            <div class="figure-caption"><strong>Table 14.5 (원문 p. 220)</strong> 세부 경로 분해 — 비피해는 <strong>친족 집단(+F$285**)</strong> 작동; 피해 가구는 친족 집단 약화(−F$104*) 대신 <strong>타 마을·도시(+F$109*)·같은 tokatoka(+F$119*)·같은 종교 개인(+F$140**)</strong> 네트워크 이전이 대체 작동!</div>
          </div>

          <div class="alert-box success">
            <div class="alert-icon"><i data-lucide="shield-check" style="color:var(--accent-emerald);"></i></div>
            <div class="alert-content">
              <strong class="alert-title">핵심 반전: 호혜성 효과로 약화된 집단 보험을 유연한 개인 네트워크가 부분 보상함</strong>
              주택 파손 가구는 집단 기여를 유지하기 어려워 호혜성 규범에 따라 집단 수령마저 줄어들지만(−F$123***), 공변 충격에 덜 오염된 <strong>타 마을·도시(+109*)</strong> 및 밀착 <strong>소친족(+119*)·종교 개인(+140**)</strong> 네트워크가 유연하게 작동하여 위험 분담 공백을 부분적으로 메워줍니다.
            </div>
          </div>

          <div class="figure-container">
            <img src="image-82.png" alt="Table 14.A1 Full Estimation Results" class="figure-img" onclick="openModal(this.src)">
            <div class="figure-caption"><strong>Table 14.A1 (원문 p. 222)</strong> 전체 통제변수 추정 결과 (생산연령 성인 수 −132***, 노인 수 −316**, 가구주 연령 +18***; R² = 0.26~0.37).</div>
          </div>
        </section>

        <!-- SECTION 4 -->
        <section id="sec-04" class="content-section">
          <div class="section-header">
            <div class="section-num">04</div>
            <h2 class="section-title">원문 각주 정밀 해설 (Footnotes 1~6, p. 223)</h2>
          </div>

          <div class="footnotes-card">
            <h4 style="color:var(--text-main); margin-bottom:0.75rem; font-size:0.95rem;"><i data-lucide="bookmark"></i> 원문 각주 (Footnotes 1~6)</h4>
            <ol>
              <li>피지는 원주민과 인도계가 거의 반반이며 본 연구는 원주민 중심. Cakaudrove 주는 본섬 Viti Levu보다 크게 낙후된 지역임.</li>
              <li>주택 파손 여부는 구호 요원과 동일한 평가 기준을 사용했고 마을 내 공지의 사실이어서 회상 오차가 극소함.</li>
              <li>토지는 <em>mataqali</em>가 공동 소유하며 피지 전체 토지의 약 83%가 공유지임.</li>
              <li>타 친족·타 마을 간 혼인이 흔하며 본 장은 현재 가구가 속한 친족 집단을 기준으로 분석함.</li>
              <li>피지 문화의 핵심 상징인 카바(kava) 의례는 음식·돗자리·수피포 등 의례용 재화 교환을 수반함.</li>
              <li>사회단체 회원(표본의 86%)으로 한정 분석해도 전체 표본과 매우 유사한 결과가 도출됨.</li>
            </ol>
          </div>
        </section>

        <!-- SECTION 5 -->
        <section id="sec-05" class="content-section">
          <div class="section-header">
            <div class="section-num">05</div>
            <h2 class="section-title">박사학위 논문 선행연구 9단계 종합 정리</h2>
          </div>
          <div class="table-container">
            <table>
              <thead><tr><th style="width:70px; text-align:center;">순서</th><th style="width:160px;">단계</th><th>Chapter 14 핵심 내용 매핑</th></tr></thead>
              <tbody>
                <tr><td style="text-align:center; font-weight:700;">1</td><td><strong>연구배경</strong></td><td>대규모 재난(공변 충격) 직후 후속 질병(개별 충격) 발생 시 네트워크 기반 vs 집단 기반 사적 이전의 차별적 작동 실증 공백.</td></tr>
                <tr><td style="text-align:center; font-weight:700;">2</td><td><strong>이론적 개념</strong></td><td>비공식 위험 분담, 공변 대 개별 충격, 네트워크 대 집단 기반 이전, 호혜성 효과(Reciprocity Effect), 다원주의적 네트워크 성과 평가.</td></tr>
                <tr><td style="text-align:center; font-weight:700;">3</td><td><strong>연구목적</strong></td><td>2003년 피지 사이클론 아미 이후 피해·비피해 가구 비교를 통해 가구주 질병에 대한 두 사적 이전 경로의 보험 기능과 대체 기제 규명.</td></tr>
                <tr><td style="text-align:center; font-weight:700;">4</td><td><strong>연구방법</strong></td><td>43개 마을 원주민 879가구(피해 545, 비피해 334), 마을 고정효과 OLS(Eq. 14.1), 피해/비피해 분리 추정 및 수령·지급·세부 경로 분해.</td></tr>
                <tr><td style="text-align:center; font-weight:700;">5</td><td><strong>연구결과</strong></td><td>비피해 가구주 질병 시 총 순이전 +F$591**(집단 지급 −F$543*, 친족 +F$285**). 피해 가구는 집단 수령 −F$123*** 약화 대신 타 마을(+109*)·같은 tokatoka(+119*)·같은 종교 개인(+140**) 작동.</td></tr>
                <tr><td style="text-align:center; font-weight:700;">6</td><td><strong>핵심 발견</strong></td><td>호혜성 효과로 약화된 집단 보험을 유연하고 지리적으로 분산된 개인 네트워크가 부분 보상하며, 비피해 집단 보험은 기여 축소로 작동함.</td></tr>
                <tr><td style="text-align:center; font-weight:700;">7</td><td><strong>연구의 한계</strong></td><td>사후 1회 횡단 자료로 재난 전 기준선 부재 및 비관측 이질성 통제 한계, 피해 가구 네트워크 보상의 불완전성(총 순이전 비유의).</td></tr>
                <tr><td style="text-align:center; font-weight:700;">8</td><td><strong>이론적 시사점</strong></td><td>사적 이전을 단일 총합으로 평가할 때의 착시를 경고하고, 경직된 집단 호혜성과 유연한 양자 네트워크의 다중 관점 분석 필요성 입증.</td></tr>
                <tr><td style="text-align:center; font-weight:700;">9</td><td><strong>후속연구 시사점</strong></td><td>재난 전후 패널 연구, 피해 가구 집단 기여 감면 제도, 원격지 개인 네트워크+공적 긴급복지 결합 KPI·Q방법론 실증 모델 개발.</td></tr>
              </tbody>
            </table>
          </div>
        </section>

        <!-- SECTION 6 -->
        <section id="sec-06" class="content-section">
          <div class="section-header">
            <div class="section-num">06</div>
            <h2 class="section-title">현장 적용 KPI 및 주관성 연구(Q방법론) 확장</h2>
          </div>

          <div class="mermaid-container">
            <div class="mermaid">
flowchart LR
    P1["1단계: 예방<br/>이중충격 고위험 매핑<br/>가구주 취약성 등록"] --> P2["2단계: 대비<br/>공적·공동체 기여 유예<br/>호혜성 배제 방지 협약"]
    P2 --> P3["3단계: 대응<br/>48h 긴급복지 선제 지급<br/>타 지역 개인망 구호 연계"]
    P3 --> P4["4단계: 복구<br/>2년 복합위기 추적<br/>소규모 돌봄·Q환류"]
            </div>
          </div>

          <h3 class="sub-section-title">현장 맞춤형 KPI (재난복지팀 고유 70% / 지역사회보장협의체·민간 협업 30%)</h3>
          <div class="table-container">
            <table>
              <thead><tr><th>분류</th><th>단계</th><th>가중치</th><th>핵심 성과지표 (KPI)</th><th>판단 근거 (Ch.14 매핑)</th><th>법적 근거</th></tr></thead>
              <tbody>
                <tr><td><strong>고유</strong></td><td>예방</td><td style="text-align:center;">15%</td><td><strong>복합 충격(재난+가구주 질병) 고위험 가구 사전 매핑률</strong></td><td>Ch.14 Tables 14.1 &amp; 14.3 (가구주 질병 13% 집중)</td><td>긴급복지지원법 제2조</td></tr>
                <tr><td><strong>고유</strong></td><td>대비</td><td style="text-align:center;">15%</td><td><strong>피해 가구 공적·공동체 분담금 자동 유예·감면 적용률</strong></td><td>Ch.14 Table 14.4 (집단 지급 −F$543* 완충 기제)</td><td>재난안전법 제66조</td></tr>
                <tr><td><strong>협업</strong></td><td>대비</td><td style="text-align:center;">10%</td><td><strong>지역·종교·친목단체 '호혜성 배제 방지' 협약 체결률</strong></td><td>Ch.14 Tables 14.4–14.5 (집단 수령 −123*** 차단)</td><td>재해구호법 제14조</td></tr>
                <tr><td><strong>고유</strong></td><td>대응</td><td style="text-align:center;">25%</td><td><strong>주택 파손+가구주 질병 이중 충격 48시간 긴급복지 지급률</strong></td><td>Ch.14 Table 14.3 (피해 가구 총 순이전 공백 보완)</td><td>긴급복지지원법 제9조</td></tr>
                <tr><td><strong>협업</strong></td><td>대응</td><td style="text-align:center;">10%</td><td><strong>타 시·도(원격지) 개인·친인척 네트워크 지정구호 연계율</strong></td><td>Ch.14 Table 14.5 (타 마을·도시 +F$109*)</td><td>재해구호법 제4조</td></tr>
                <tr><td><strong>고유</strong></td><td>복구</td><td style="text-align:center;">15%</td><td><strong>가구 특성별(고령·연령) 사후 2년 복합 위기 추적 관리율</strong></td><td>Ch.14 Table 14.A1 (연령 +24***, 노인 −368*)</td><td>재난안전법 제66조</td></tr>
                <tr><td><strong>협업</strong></td><td>복구</td><td style="text-align:center;">10%</td><td><strong>소규모 밀착 네트워크(이웃·종교 소모임) 생활 돌봄 연계율</strong></td><td>Ch.14 Table 14.5 (같은 tokatoka +119*, 종교 +140**)</td><td>재해구호법 제14조</td></tr>
              </tbody>
            </table>
          </div>

          <div class="info-card">
            <div class="card-title"><i data-lucide="users"></i> 주관성 연구(Q방법론) 36개 진술문 및 4대 예상 유형 (상세는 chapter14-subnote.md 참조)</div>
            <div style="font-size:0.88rem; line-height:1.75;">
              <strong>유형 1: 공적 긴급보완·이중충격 방어형</strong> — 주택 파손+가구주 질병 이중 위기에서 48시간 공적 긴급지원 최우선.<br/>
              <strong>유형 2: 원격지·개인 네트워크 유연성 신뢰형</strong> — 타 지역 친인척 및 밀착 개인 유대망의 신속한 보상력 중시.<br/>
              <strong>유형 3: 기여 감면·호혜성 완화 중시형</strong> — 피해 가구의 분담금·공과금 유예 및 공동체 회비 면제 제도 강조.<br/>
              <strong>유형 4: 민관 하이브리드·취약가구 표적형</strong> — 가구주 연령·가구 구성 지표 기반 공적 복지+소규모 돌봄 결합 요구.
            </div>
          </div>
        </section>
"""

build_html(
    title="재난관리연구방법론 | Chapter 14. 재난 후 사적 이전의 네트워크 기반 대 집단 기반 구조",
    subtitle="Chapter 14 정밀 학술 분석",
    breadcrumb_ch="Chapter 14",
    breadcrumb_label="네트워크 대 집단 기반 사적 이전",
    prev_href="chapter13_subnote.html",
    prev_label="이전: Ch.13 목축 네트워크",
    next_href="chapter15_subnote.html",
    next_label="다음: Ch.15 동일본",
    nav_items=[
        ("sec-01", "wind", "1. 서론 및 피지 맥락 (T14.1)"),
        ("sec-02", "repeat", "2. 사적 이전 실태 (T14.2)"),
        ("sec-03", "bar-chart-3", "3. 계량 실증 분석 (Eq.14.1, T14.3–A1)"),
        ("sec-04", "bookmark", "4. 원문 각주 해설 (1~6)"),
        ("sec-05", "file-text", "5. 박사학위 선행연구 9단계"),
        ("sec-06", "shield-alert", "6. 현장 적용 KPI 및 Q방법론"),
    ],
    hero_tags=[
        ("tag-chapter", "Chapter 14"),
        ("tag-category", "피지 사이클론 아미 (n = 879)"),
        ("tag-academic", "네트워크 대 집단 이전 · 호혜성 효과"),
    ],
    hero_ko="재난 후 사적 이전(Private Transfers)의 네트워크 기반 대 집단 기반 구조",
    hero_en="Network-Based Versus Group-Based Private Transfers After a Disaster",
    authors_html="""          <div class="author-item"><i data-lucide="user"></i><span><strong>Yoshito Takasaki</strong> (The University of Tokyo)</span></div>
          <div class="author-item"><i data-lucide="book"></i><span>Elsevier (2015), pp. 209–223 | Fiji 43개 마을 879가구 실증</span></div>""",
    main_html=ch14_main,
    output_path="/Users/sg/Project/SNA/subnote/chapter14_subnote.html",
)
