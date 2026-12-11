# -*- coding: utf-8 -*-
import re

with open("/Users/sg/Project/SNA/subnote/chapter15_subnote.html", "r", encoding="utf-8") as f:
    tpl = f.read()

# Extract reusable head/style (everything up to <body>) and footer script (from <!-- Image Modal --> to end)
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
# CHAPTER 16 HTML
# ==============================================================================
ch16_main = r"""
        <!-- SECTION 1 -->
        <section id="sec-01" class="content-section">
          <div class="section-header">
            <div class="section-num">01</div>
            <h2 class="section-title">서론 및 이론적 배경 (pp. 239–241)</h2>
          </div>

          <div class="info-card">
            <div class="card-title"><i data-lucide="info"></i> 재난 후 정신건강의 성별 격차와 돌봄 부담</div>
            <ul style="padding-left:1.25rem; line-height:1.8;">
              <li><strong>여성의 외상후 스트레스(PTSD) 고위험</strong>: 전 세계 31개 재난·화재 연구 리뷰(Tolin &amp; Foa, 2006)에서 여성은 남성보다 PTSD 증상을 보일 가능성이 <strong>2배 이상</strong>(생명 위협 재난 한정 시 <strong>2.5배 이상</strong>) 높음.</li>
              <li><strong>비서구권에서 두드러지는 격차</strong>: 177개 재난 연구 리뷰(Norris et al., 2002)에서 성별 차이를 검정한 45개 표본 중 <strong>42개 표본</strong>에서 여성의 스트레스가 더 높았으며, 미국·멕시코 비교(Norris et al., 2001)에서 여성의 PTSD 하위척도(침투·회피·각성) 점수가 남성보다 <strong>15~30%</strong> 높음.</li>
              <li><strong>돌봄 부담과 남성 부재</strong>: 여성은 가족·지역사회 일차 돌봄 제공자이자 지지 제공자이며(Cutter, 1995; Enarson, 2001), 에콰도르(Faas et al., 2014)와 중앙아시아(Halvorson &amp; Hamilton, 2007) 연구에서는 남성의 원거리 노동 부재나 실업이 여성의 돌봄 부담을 더욱 가중시킴.</li>
              <li><strong>호혜성의 양날의 검 (Double-edged sword of reciprocity)</strong>: 사회적 지지는 보호 요인이자 위험 요인임(Noh &amp; Avison, 1996). 자원이 부족한 여성에게 타인을 도와야 하는 사회적 의무는 정신건강 악화로 이어지며(Kawachi &amp; Berkman, 2001), Faas et al.(2014)은 에콰도르 재정착지에서 여성이 받는 것보다 <strong>더 많은 지지를 제공</strong>함을 확인함.</li>
            </ul>
          </div>
        </section>

        <!-- SECTION 2 -->
        <section id="sec-02" class="content-section">
          <div class="section-header">
            <div class="section-num">02</div>
            <h2 class="section-title">연구 설계 및 맥락: 7개 현장과 Egonet 측정 (pp. 241–245)</h2>
          </div>

          <div class="info-card">
            <div class="card-title"><i data-lucide="map-pin"></i> 조사 지역(멕시코 2곳·에콰도르 5곳) 및 층화표본(n = 460)</div>
            <p>2007~2009년 화산(포포카테페틀, 퉁구라우아) 및 홍수·산사태 피해를 겪은 <strong>7개 커뮤니티</strong>에서 남녀 균등 층화무작위표본으로 <strong>총 460건</strong>(우울 n=460, PTSD n=332)의 심층 인터뷰(45분~2시간)를 실시했습니다. 종속변수는 <strong>CES-D(20문항, 0~40점)</strong>와 <strong>WHO CIDI(17문항, 0~17)</strong>이며 두 척도 간 상관은 $R = 0.483\ (p < .005)$입니다.</p>
          </div>

          <div class="figure-container">
            <img src="image-53.png" alt="Table 16.1 Study Sites and Characteristics" class="figure-img" onclick="openModal(this.src)">
            <div class="figure-caption"><strong>Table 16.1 (원문 p. 242)</strong> 멕시코(San Pedro, Ayotzingo) 및 에콰도르(Penipe Viejo, Penipe Nuevo, Pusuca, Pillate, San Juan) 7개 조사 지역 특성.</div>
          </div>

          <div class="figure-container">
            <img src="image-54.png" alt="FIGURE 16.1 Images from the Ecuador and Mexico field sites" class="figure-img" onclick="openModal(this.src)">
            <div class="figure-caption"><strong>FIGURE 16.1 (원문 p. 242)</strong> 에콰도르 및 멕시코 현장 조사 지역 사진.</div>
          </div>

          <div class="figure-container">
            <img src="image-55.png" alt="Table 16.2 Sample Sizes for Dependent Variables, by Site" class="figure-img" onclick="openModal(this.src)">
            <div class="figure-caption"><strong>Table 16.2 (원문 p. 244)</strong> 지역별 외상후 스트레스(n=332) 및 우울(n=460) 분석 표본 수.</div>
          </div>

          <div class="info-card">
            <div class="card-title"><i data-lucide="share-2"></i> 개인 네트워크(Egonet) 3대 독립변수군 (9개 변수)</div>
            <p style="margin-bottom:0.5rem;">이름 생성기(McCarty, 2002a)로 45명을 나열한 뒤 <strong>25명을 무작위 추출</strong>하여 600쌍의 상호작용을 측정함:</p>
            <ul style="padding-left:1.25rem; line-height:1.8;">
              <li><strong>1. 네트워크 구성 (Composition)</strong>: 가족 비율(<code>% Family</code>), 동성 비율(<code>% Same Gender</code>), 자아와의 평균 연령 차이(<code>Age Difference From Ego</code>).</li>
              <li><strong>2. 네트워크 지지 (Support)</strong>: 재난·복구 정서적 지지, 과거 물질적 지지, 재난·복구 정보적 지지 제공자 비율.</li>
              <li><strong>3. 네트워크 구조 (Structure, 자연로그 변환)</strong>: 평균 매개중심성(<code>Avg. Betweenness</code>), 연결 요소 수(<code>Components</code>), 밀도/평균 연결정도(<code>Density or Mean Degree</code>).</li>
            </ul>
          </div>
        </section>

        <!-- SECTION 3 -->
        <section id="sec-03" class="content-section">
          <div class="section-header">
            <div class="section-num">03</div>
            <h2 class="section-title">성별 정신건강 차이 검정 (Tables 16.3–16.8)</h2>
          </div>

          <div class="alert-box info">
            <div class="alert-icon"><i data-lucide="bar-chart-2" style="color:var(--accent-primary);"></i></div>
            <div class="alert-content">
              <strong class="alert-title">핵심 요약: 성별 격차는 '고영향 지역'에서 집중 발현되며 지역별 편차가 큼</strong>
              • 전체 표본(Table 16.4)에서 여성이 PTSD(8.3 vs 7.4, p=.067)와 우울(11.9 vs 8.7, p=.000) 모두 높음.<br/>
              • 피해 수준별 비교(Table 16.6)에서 <strong>저영향 지역은 남녀 차이 없음</strong>; <strong>고영향 지역</strong>에서만 PTSD(p&lt;.05)와 우울(p&lt;.005) 모두 여성이 유의하게 높음.<br/>
              • 효과크기(Table 16.8, 회색 셀): PTSD 3개 지역(San Pedro 0.48, Ayotzingo 0.59, Pillate −0.65), 우울 5개 지역(San Pedro −0.47, Ayotzingo −0.52, Penipe Nuevo −0.54, Pusuca −0.66, Pillate −0.87)에서 실질적 효과 확인(최대 Pillate 우울 $d=-0.87, r^2=0.16$).
            </div>
          </div>

          <div class="figure-container">
            <img src="image-56.png" alt="Table 16.3" class="figure-img" onclick="openModal(this.src)">
            <div class="figure-caption"><strong>Table 16.3 (원문 p. 246)</strong> 고수준 스트레스(8개 이상) 및 우울(9점 이상) 경험 남녀 비율(%).</div>
          </div>

          <div class="figure-container">
            <img src="image-57.png" alt="Table 16.4" class="figure-img" style="max-width:680px;" onclick="openModal(this.src)">
            <div class="figure-caption"><strong>Table 16.4 (원문 p. 247)</strong> 성별 외상후 스트레스 및 우울 척도 평균 차이.</div>
          </div>

          <div class="figure-container">
            <img src="image-58.png" alt="Table 16.5" class="figure-img" onclick="openModal(this.src)">
            <div class="figure-caption"><strong>Table 16.5 (원문 p. 248)</strong> 지역별 남녀 정신건강 증상 수 T-검정 (Ayotzingo·Pillate 양 척도 유의; Penipe Nuevo·Pusuca 재정착지는 우울만 유의).</div>
          </div>

          <div class="figure-container">
            <img src="image-59.png" alt="Table 16.6" class="figure-img" onclick="openModal(this.src)">
            <div class="figure-caption"><strong>Table 16.6 (원문 p. 248)</strong> 피해 수준(저영향 vs 고영향)별 남녀 정신건강 차이.</div>
          </div>

          <div class="figure-container">
            <img src="image-60.png" alt="Table 16.7" class="figure-img" style="max-width:680px;" onclick="openModal(this.src)">
            <div class="figure-caption"><strong>Table 16.7 (원문 p. 248)</strong> 피해 수준별 성별 효과크기 (Cohen's d 및 r²).</div>
          </div>

          <div class="figure-container">
            <img src="image-61.png" alt="Table 16.8" class="figure-img" onclick="openModal(this.src)">
            <div class="figure-caption"><strong>Table 16.8 (원문 p. 248)</strong> 지역별 성별 효과크기 (회색 음영 셀 = 실질적 효과 크기 가능 영역).</div>
          </div>
        </section>

        <!-- SECTION 4 -->
        <section id="sec-04" class="content-section">
          <div class="section-header">
            <div class="section-num">04</div>
            <h2 class="section-title">개인 네트워크 특성과 정신건강 상관분석 (Tables 16.9–16.11)</h2>
          </div>

          <h3 class="sub-section-title">1. 네트워크 구성 (Table 16.9) — 가족 비율의 성별 역설과 동성 유대의 보호</h3>
          <div class="figure-container">
            <img src="image-62.png" alt="Table 16.9" class="figure-img" onclick="openModal(this.src)">
            <div class="figure-caption"><strong>Table 16.9 (원문 p. 249)</strong> 개인 네트워크 구성과 우울·외상후 스트레스의 상관관계 (Pearson's R).</div>
          </div>
          <div class="info-card">
            <p>• <strong>고영향 지역 여성</strong>: 가족 비율이 높을수록 우울($+0.18^*$)과 PTSD($+0.14^+$)가 높아져 가족 돌봄 부담을 시사함. 반면 <strong>동성 비율(성별 동류성)</strong>은 고영향 지역에서 남성(우울 $-0.15^+$)과 여성(우울 $-0.12^+$, PTSD $-0.16^*$) 모두에게 보호 요인으로 작용함.</p>
          </div>

          <h3 class="sub-section-title">2. 네트워크 지지 (Table 16.10) — 수혜 지지와 PTSD의 정(+)의 상관</h3>
          <div class="figure-container">
            <img src="image-63.png" alt="Table 16.10" class="figure-img" onclick="openModal(this.src)">
            <div class="figure-caption"><strong>Table 16.10 (원문 p. 249)</strong> 개인 네트워크 지지(물질·정보·정서)와 정신건강의 상관관계.</div>
          </div>
          <div class="info-card">
            <p>• 저영향 지역에서는 <strong>남성</strong>(정보 $+0.16^+$, 정서 $+0.43^+$), 고영향 지역에서는 <strong>여성</strong>(물질 $+0.14^+$, 정보 $+0.19^*$, 정서 $+0.20^*$)이 더 많은 지지를 받을수록 PTSD가 높음. 이는 ① 고통이 큰 사람이 더 많은 지지를 받거나, ② 호혜 의무에 따른 사회적 책임 부담이 스트레스를 가중시킬 가능성을 시사함.</p>
          </div>

          <h3 class="sub-section-title">3. 네트워크 구조 (Table 16.11) — 고밀도 네트워크의 보편적 보호 효과</h3>
          <div class="figure-container">
            <img src="image-64.png" alt="Table 16.11" class="figure-img" onclick="openModal(this.src)">
            <div class="figure-caption"><strong>Table 16.11 (원문 p. 250)</strong> 개인 네트워크 구조(매개중심성·컴포넌트·밀도)와 정신건강의 상관관계.</div>
          </div>
          <div class="alert-box success">
            <div class="alert-icon"><i data-lucide="shield-check" style="color:var(--accent-emerald);"></i></div>
            <div class="alert-content">
              <strong class="alert-title">고영향 지역에서 '밀도(폐쇄적 네트워크)'는 남녀 모두의 정신건강을 보호함</strong>
              고영향 지역에서 밀도/평균 연결정도(Density/Mean Degree)는 여성의 우울(−0.17*)·PTSD(−0.15+)와 남성의 PTSD(−0.18+) 모두를 유의하게 낮췄습니다. Kalish &amp; Robins(2006)의 이론에 비추어 볼 때 재난 경험 자체가 취약성 지각을 통해 긴밀한 집단 네트워크를 형성하는 자연적 보호 경향일 수 있습니다.
            </div>
          </div>
        </section>

        <!-- SECTION 5 -->
        <section id="sec-05" class="content-section">
          <div class="section-header">
            <div class="section-num">05</div>
            <h2 class="section-title">결론 및 원문 각주 (pp. 250–252)</h2>
          </div>

          <div class="info-card">
            <div class="card-title"><i data-lucide="sparkles"></i> 핵심 결론 및 정책 시사점</div>
            <ul style="padding-left:1.25rem; line-height:1.8;">
              <li><strong>재난 전 정신건강 훈련 및 성별 맞춤 지원</strong>: 남녀의 지지망 작동 방식과 재정착 후 네트워크 재건 과정이 다르므로 성별·맥락 맞춤형 개입이 필수적임.</li>
              <li><strong>재정착지의 특수성</strong>: 에콰도르 두 재정착지(Penipe Nuevo, Pusuca)에서는 통상 공변하는 PTSD와 우울이 분리되어 여성의 우울만 유의하게 높았으며, 남성의 원거리 일자리 부재가 취약성을 가중시킴.</li>
            </ul>
          </div>

          <div class="footnotes-card">
            <h4 style="color:var(--text-main); margin-bottom:0.75rem; font-size:0.95rem;"><i data-lucide="bookmark"></i> 원문 각주 정밀 해설 (Footnotes 1~4)</h4>
            <ol>
              <li>밀파(Milpa) 농업: 옥수수·콩·호박을 공생 혼합 재배하는 메소아메리카 전통 농업.</li>
              <li>Penipe Viejo와 Penipe Nuevo는 하나의 행정 단위이나 구 시가지와 신설 재정착지를 구분하기 위해 편의상 명명함.</li>
              <li>CES-D 및 CIDI 척도는 Norris &amp; Murphy의 멕시코 4개 도시 연구(RO1 MH51278)와 동일한 척도임.</li>
              <li>Cohen(1992) 효과크기 기준: d=0.8(79%, 비겹침 47.4%), d=0.5(69%, 비겹침 33.0%), d=0.2(58%, 비겹침 14.7%), d=0.0(50%, 0%).</li>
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
              <thead><tr><th style="width:70px; text-align:center;">순서</th><th style="width:160px;">단계</th><th>Chapter 16 핵심 내용 매핑</th></tr></thead>
              <tbody>
                <tr><td style="text-align:center; font-weight:700;">1</td><td><strong>연구배경</strong></td><td>여성의 PTSD 고위험(2배 이상), 돌봄 부담과 낮은 사회적 지지. 미국 중심을 넘어 중남미(멕시코·에콰도르) 재난·재정착 공동체 검증 필요.</td></tr>
                <tr><td style="text-align:center; font-weight:700;">2</td><td><strong>이론적 개념</strong></td><td>성별 개인 네트워크(구성·지지·구조), 호혜성의 양날의 검(Noh &amp; Avison, 1996), 취약성 지각에 따른 폐쇄적 네트워크 형성(Kalish &amp; Robins, 2006).</td></tr>
                <tr><td style="text-align:center; font-weight:700;">3</td><td><strong>연구목적</strong></td><td>멕시코·에콰도르 7개 재난 지역에서 성별·피해 수준별 우울·PTSD 차이 및 개인 네트워크 9개 변수의 설명력 검증.</td></tr>
                <tr><td style="text-align:center; font-weight:700;">4</td><td><strong>연구방법</strong></td><td>2007~2009년 7개 지역 층화무작위표본 460명(PTSD 332명). CES-D, WHO CIDI, Egonet(45명 중 25명 추출), T-검정, Cohen's d·r², Pearson's R.</td></tr>
                <tr><td style="text-align:center; font-weight:700;">5</td><td><strong>연구결과</strong></td><td>고영향 지역에서만 여성의 PTSD·우울 유의 상승(Pillate 우울 d=−0.87). 고영향 여성은 가족 비율↑·지지 수혜↑ 시 증상 악화, 밀도·동성 비율↑ 시 보호.</td></tr>
                <tr><td style="text-align:center; font-weight:700;">6</td><td><strong>핵심 발견</strong></td><td>가족 중심망은 고영향 여성에게 돌봄 부담이 될 수 있으나 고밀도·동성 네트워크는 남녀 모두를 보호. 재정착지에서는 여성 우울이 PTSD와 분리되어 급증.</td></tr>
                <tr><td style="text-align:center; font-weight:700;">7</td><td><strong>연구의 한계</strong></td><td>횡단 상관분석으로 인과 방향(양방향성) 미확정, 재난 전후 네트워크 변화 종단 미측정, 일부 지역 PTSD 소표본(San Pedro n=12).</td></tr>
                <tr><td style="text-align:center; font-weight:700;">8</td><td><strong>이론적 시사점</strong></td><td>사회적 지지의 일방향 보호 가정을 반박하고 성별·피해수준·호혜부담에 따른 다차원적 네트워크 성과 규명.</td></tr>
                <tr><td style="text-align:center; font-weight:700;">9</td><td><strong>후속연구 시사점</strong></td><td>성인지적 재난 심리·네트워크 회복 KPI 설계 및 Q방법론 기반 여성 돌봄제공자·남성 근로자·구호인력 인식 유형화.</td></tr>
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
    P1["1단계: 예방<br/>성별·돌봄 취약가구 DB<br/>재난 전 심리훈련"] --> P2["2단계: 대비<br/>동성·고밀도 자조망 육성<br/>이웃 단위 배치 계획"]
    P2 --> P3["3단계: 대응<br/>고영향지 72h 심리선별<br/>비호혜적 공적 돌봄 투입"]
    P3 --> P4["4단계: 복구<br/>재정착지 여성 우울 관리<br/>Q방법론 인식 유형 환류"]
            </div>
          </div>

          <h3 class="sub-section-title">현장 맞춤형 KPI (재난구호·소방 고유 70% / 지자체·보건 협업 30%)</h3>
          <div class="table-container">
            <table>
              <thead><tr><th>분류</th><th>단계</th><th>가중치</th><th>핵심 성과지표 (KPI)</th><th>판단 근거 (Ch.16 매핑)</th><th>법적 근거</th></tr></thead>
              <tbody>
                <tr><td><strong>고유</strong></td><td>예방</td><td style="text-align:center;">20%</td><td><strong>고위험지 성별·돌봄 취약가구 사전 심리훈련 이수율</strong></td><td>Ch.16 §4 재난 전 정신건강 훈련 필요성</td><td>재난안전법 제25조의2</td></tr>
                <tr><td><strong>고유</strong></td><td>대비</td><td style="text-align:center;">25%</td><td><strong>임시주거 내 고밀도 이웃·동성 자조그룹 배치률</strong></td><td>Ch.16 Table 16.9(동성)·16.11(고밀도 보호)</td><td>재해구호법 제4·5조</td></tr>
                <tr><td><strong>고유</strong></td><td>대응</td><td style="text-align:center;">25%</td><td><strong>고영향 피해지 72시간 내 PTSD·우울 조기 선별률</strong></td><td>Ch.16 Table 16.6–16.8(고영향지 격차 발현)</td><td>재해구호법 제4조의2</td></tr>
                <tr><td><strong>협업</strong></td><td>복구</td><td style="text-align:center;">15%</td><td><strong>여성 돌봄제공자 비호혜적 공적 돌봄·심리 연계율</strong></td><td>Ch.16 Table 16.9(가족비율 +0.18*)·16.10(호혜부담)</td><td>정신건강복지법 제15조의2</td></tr>
                <tr><td><strong>협업</strong></td><td>복구</td><td style="text-align:center;">15%</td><td><strong>재정착지 남성 장기 부재 가구 네트워크 유지 지원률</strong></td><td>Ch.16 §1.2·§4 남성 출타 부재 및 여성 우울 상승</td><td>재난안전법 제59조</td></tr>
              </tbody>
            </table>
          </div>

          <div class="info-card">
            <div class="card-title"><i data-lucide="users"></i> 주관성 연구(Q방법론) 36개 진술문 및 4대 예상 유형 (상세 목록은 chapter16-subnote.md 참조)</div>
            <div style="font-size:0.88rem; line-height:1.75;">
              <strong>유형 1: 성인지적 돌봄 부담·우울 집중 개입형</strong> — 고영향·재정착지 여성의 돌봄 부담과 장기 우울 해소를 최우선시.<br/>
              <strong>유형 2: 호혜 부담 경감·공적 지지 우선형</strong> — 사적 네트워크의 보답 의무 스트레스를 경감할 비호혜적 공공 지원 강조.<br/>
              <strong>유형 3: 고밀도·동성 자조망 보호 중시형</strong> — 고밀도 이웃 단위 공동 재정착과 동성 자조모임 육성 강조.<br/>
              <strong>유형 4: 지역 맥락·생계 통합 회복형</strong> — 지역별 편차와 남성 원거리 근로 부재 등 구조적 생계 맥락 해결 중시.
            </div>
          </div>
        </section>
"""

build_html(
    title="재난관리연구방법론 | Chapter 16. 멕시코·에콰도르 개인 네트워크와 성별 재난 후 웰빙",
    subtitle="Chapter 16 정밀 학술 분석",
    breadcrumb_ch="Chapter 16",
    breadcrumb_label="성별 개인 네트워크와 웰빙",
    prev_href="chapter15_subnote.html",
    prev_label="이전: Ch.15 동일본",
    next_href="chapter17_subnote.html",
    next_label="다음: Ch.17 정책 종합",
    nav_items=[
        ("sec-01", "book-open", "1. 서론 및 이론적 배경"),
        ("sec-02", "map-pin", "2. 7개 현장 및 Egonet 설계"),
        ("sec-03", "bar-chart-3", "3. 성별 정신건강 차이 (T16.3–8)"),
        ("sec-04", "share-2", "4. 개인 네트워크 상관 (T16.9–11)"),
        ("sec-05", "bookmark", "5. 결론 및 원문 각주 (1~4)"),
        ("sec-06", "file-text", "6. 박사학위 선행연구 9단계"),
        ("sec-07", "shield-alert", "7. 현장 적용 KPI 및 Q방법론"),
    ],
    hero_tags=[
        ("tag-chapter", "Chapter 16"),
        ("tag-category", "멕시코 & 에콰도르 7개 지역"),
        ("tag-academic", "성별 개인 네트워크 & 정신건강"),
    ],
    hero_ko="멕시코와 에콰도르의 개인 네트워크와 장기적 성별 재난 후 웰빙",
    hero_en="Personal Networks and Long-Term Gendered Postdisaster Well-Being in Mexico and Ecuador",
    authors_html="""          <div class="author-item"><i data-lucide="user"></i><span><strong>Graham A. Tobin, Linda M. Whiteford</strong> (Univ. of South Florida)</span></div>
          <div class="author-item"><i data-lucide="user"></i><span><strong>Christopher McCarty</strong> (Univ. of Florida)</span></div>
          <div class="author-item"><i data-lucide="user"></i><span><strong>Arthur D. Murphy</strong> (UNC-Greensboro)</span></div>
          <div class="author-item"><i data-lucide="user"></i><span><strong>Eric C. Jones</strong> (UTHealth Houston)</span></div>
          <div class="author-item"><i data-lucide="book"></i><span>Elsevier (2017), pp. 239–252 | DOI: 10.1016/B978-0-12-805196-2.00016-9</span></div>""",
    main_html=ch16_main,
    output_path="/Users/sg/Project/SNA/subnote/chapter16_subnote.html",
)


# ==============================================================================
# CHAPTER 17 HTML
# ==============================================================================
ch17_main = r"""
        <!-- SECTION 1 -->
        <section id="sec-01" class="content-section">
          <div class="section-header">
            <div class="section-num">01</div>
            <h2 class="section-title">도입 개관 및 재난 맥락의 SNA: 이분법을 넘어 (pp. 256–258)</h2>
          </div>

          <div class="info-card">
            <div class="card-title"><i data-lucide="compass"></i> 교재 전 장(Ch.1~16)의 정책·실무 종합과 2대 행동 촉구</div>
            <ul style="padding-left:1.25rem; line-height:1.8;">
              <li><strong>기존 행정 계획의 맹점</strong>: 정부·기관 주도의 재난 계획·대응·복구는 정보 흐름과 유·무형 복구 수요를 매개하는 지역사회 구조와 비공식 교환을 간과함(Harris &amp; Doerfel, Ch.6).</li>
              <li><strong>숨은 핵심 노드와 비공식 교환</strong>: 핵심 노드는 공식 지도자가 아니라 <strong>"현관(porch)에 앉아 정보 흐름의 중심이 되는 어르신"</strong>일 수 있음. 2010년 BP 원유 유출 사고 당시 어업 상실로 타지 가족에게 해산물을 보내지 못하게 되자 원거리 가족의 사회적·문화적 유대까지 단절됨(Maldonado, 2014a).</li>
              <li><strong>국제 정책 프레임워크의 진화</strong>: <strong>센다이 프레임워크(2015–2030)</strong>는 과학·연구기관 및 기존 네트워크 조정을 통한 위험 이해와 인간 이동성의 지지 기제 역할을 명시(UNISDR, 2015b). UN·세계은행·EU의 <strong>PDNA</strong>는 경제 손실(DaLA)에 더해 사회연결망 손실을 다루는 <strong>인간복구수요평가(HRNA)</strong>를 도입함.</li>
              <li><strong>이분법(Binary Framing) 탈피</strong>: 여전히 많은 정책이 네트워크를 <strong>'단절됨/단절되지 않음(on/off)'</strong> 이분법으로만 취급하나(Faas et al., 2015), 실제 사회 체계의 수준·밀도·구조·권력 위계를 정밀 측정해야 함.</li>
            </ul>
          </div>
        </section>

        <!-- SECTION 2 -->
        <section id="sec-02" class="content-section">
          <div class="section-header">
            <div class="section-num">02</div>
            <h2 class="section-title">재난 대응에서의 네트워크 (pp. 259–260)</h2>
          </div>
          <div class="table-container">
            <table>
              <thead><tr><th style="width:220px;">핵심 영역</th><th style="width:95px; text-align:center;">연계 장</th><th>정책 및 실무 적용 지침</th></tr></thead>
              <tbody>
                <tr><td><strong>조직 간 협력 &amp; 집합 네트워크 평가</strong></td><td style="text-align:center;">Ch.3, 5, 7</td><td>단일 기관 단독 대응 불가. 개별 기관이 아닌 <strong>집합 사건대응 네트워크(IRN)</strong> 전체의 네트워크 성과를 평가하는 실무 지표 필요.</td></tr>
                <tr><td><strong>확대 친족 지지 기제</strong></td><td style="text-align:center;">Ch.8</td><td>재난 충격 시 잠재된 <strong>확대 친족(extended kin)</strong> 유대가 활성화되고 친구 유대가 약화됨. 대응 프로그램에 확대 친족 지원 경로 반영 필요.</td></tr>
                <tr><td><strong>소셜미디어 핵심 정보원 노출</strong></td><td style="text-align:center;">Ch.7, 10</td><td>트위터 주의 집중 네트워크 재편 및 휴대전화 활동 데이터 분석을 통해 숨겨진 핵심 정보원과 구호 투입 경로를 노출.</td></tr>
                <tr><td><strong>사전 지역 이해관계자 네트워크</strong></td><td style="text-align:center;">Ch.6</td><td>미국 NRF 등 공식 체계가 놓치는 지역 이해관계자·풀뿌리 유대는 정보 중개 효율이 가장 높으므로 사전 계획에 편입해야 함.</td></tr>
                <tr><td><strong>민관 시너지 포착</strong></td><td style="text-align:center;">Ch.4</td><td>네트워크 분석을 통해 사회적으로 고립된 생존자를 정밀 표적화하고 정부-비정부 비상관리팀 간 시너지와 지원 범위 확대.</td></tr>
              </tbody>
            </table>
          </div>
        </section>

        <!-- SECTION 3 -->
        <section id="sec-03" class="content-section">
          <div class="section-header">
            <div class="section-num">03</div>
            <h2 class="section-title">재난 복구에서의 네트워크 (pp. 260–263)</h2>
          </div>

          <div class="info-card">
            <div class="card-title"><i data-lucide="git-merge"></i> 시민사회, 친족 배태성, 경계조직(Boundary Organizations)과 가교자</div>
            <ul style="padding-left:1.25rem; line-height:1.8;">
              <li><strong>사전 신뢰와 시민사회 장기 진화 (Ch.10, Ch.11)</strong>: 캔터베리 지진(Ch.11)의 사전 신뢰 경로와 원촨 대지진 3년 후(Ch.10) 풀뿌리 시민사회의 장기 관계 유지가 참여적 복구(PDNA/HRNA)의 토대임.</li>
              <li><strong>친족 배태성과 연구 윤리 (Ch.8, Ch.9)</strong>: 가족이 복구 지원의 중심이나 <strong>잠재적 유대와 실현된 유대</strong>를 구분해야 함. 위기 직후 주민에게 네트워크 조사를 강행하는 것은 비윤리적이므로 <strong>재난 전 사전 조사</strong>나 복구 진전 후 존중을 담은 조사가 필요함.</li>
              <li><strong>경계조직(Boundary Organizations)과 링크-탱크(Link-Tanks)</strong>: 불신·권력 불균형·문화 갈등을 넘어 협상가·번역가로 기능함(Ch.3, Ch.6, Ch.11). 단, <strong>경계조직과 가교 행위자 모두 취약성(vulnerability)에 노출</strong>되므로 정책적으로 보호해야 함(Ch.2).</li>
              <li><strong>연구자의 윤리적 가교 책임</strong>: 소외 공동체를 대신해 정책 기회에 접근하는 연구자는 문화적으로 민감한 정보를 보호하면서 공동체의 목소리를 신중히 전달해야 함(Maldonado, 2014b).</li>
            </ul>
          </div>
        </section>

        <!-- SECTION 4 -->
        <section id="sec-04" class="content-section">
          <div class="section-header">
            <div class="section-num">04</div>
            <h2 class="section-title">재난 적응에서의 네트워크: 11대 정책 의제 (pp. 263–266)</h2>
          </div>

          <div class="alert-box warning">
            <div class="alert-icon"><i data-lucide="globe" style="color:var(--accent-amber);"></i></div>
            <div class="alert-content">
              <strong class="alert-title">기후 재난 실향의 급증과 공동체 단위 이주(Community-Wide Relocation)의 시급성</strong>
              2007~2014년 연평균 <strong>2,250만 명(매일 62,000명)</strong>이 기후·기상 재난으로 실향했으며(NRC &amp; IDMC, 2015), 자연재해 건수는 2배 증가(10건 중 9건 기후 관련)했습니다. 동일본 대지진(Ch.15)에서 입증되었듯 <strong>인적 네트워크 상실이 이주의 핵심 동인</strong>이므로, FEMA의 개별 가구 매입(buyout)처럼 공동체를 해체하는 방식에서 벗어나 <strong>공동체 단위 이주 및 주거·네트워크 동시 재건</strong>으로 전환해야 합니다.
            </div>
          </div>

          <div class="info-card">
            <div class="card-title"><i data-lucide="layers"></i> 재난 적응 핵심 원칙 종합</div>
            <ul style="padding-left:1.25rem; line-height:1.8;">
              <li><strong>비공식 위험공유의 창발 효과 (Ch.13, Ch.14)</strong>: 피지 호혜 안전망 약화(Ch.14)와 카메룬 가축 이전의 창발적 위험관리 효과(Ch.13)를 정책에 반영.</li>
              <li><strong>내재적 유연성 (Ch.11, Ch.12, Ch.16)</strong>: 네트워크 수준 전략에 인종·계급·성별 맥락을 반영하는 유연성 내재화.</li>
              <li><strong>사회적 뿌리 해결 &amp; '농촌에 살 권리'</strong>: 재난위험경감 명목의 개발 중심 강제 이주를 경계하고, 도시 시장 편입 대신 전통 생계·비공식 교환 관행을 유지할 권리(Marino &amp; Lazrus, 2015)를 보장.</li>
              <li><strong>사람 중심 프레임워크 &amp; 인간 기반 소통 경로</strong>: 지역 지식(local knowledge) 포용, 기술 채널을 넘어선 인간 기반 소통 경로 구축, 미국 <strong>제3차 국가기후평가(2010–14)</strong> SNA처럼 누락 이해관계자 진단(Cloyd et al., 2015).</li>
            </ul>
          </div>
        </section>

        <!-- SECTION 5 -->
        <section id="sec-05" class="content-section">
          <div class="section-header">
            <div class="section-num">05</div>
            <h2 class="section-title">결론: 국제 재난 정책 프레임워크 지침 (pp. 266–267)</h2>
          </div>

          <div class="alert-box success">
            <div class="alert-icon"><i data-lucide="sparkles" style="color:var(--accent-emerald);"></i></div>
            <div class="alert-content">
              <strong class="alert-title">정책의 문을 계속 두드리며, 우리 자신의 네트워크를 맵핑하라</strong>
              사회과학자들의 30년 넘는 지속적 요구는 DaLA에서 HRNA로, 효고에서 센다이 프레임워크로의 전환을 이끌어냈습니다. SNA 시각화는 정책결정자가 소화할 수 있는 <strong>간결하고 명확한 스토리</strong>와 결합되어야 하며, 연구자와 실무자 스스로가 <strong>자신의 사회연결망을 맵핑</strong>하여 가장 뜻밖의 자리에서 변화를 이끌 전략적 경로를 찾아내야 합니다.
            </div>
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
              <thead><tr><th style="width:70px; text-align:center;">순서</th><th style="width:160px;">단계</th><th>Chapter 17 핵심 내용 매핑</th></tr></thead>
              <tbody>
                <tr><td style="text-align:center; font-weight:700;">1</td><td><strong>연구배경</strong></td><td>기후 재난 실향 급증(연 2,250만 명). 기존 행정 계획이 지역 네트워크를 무시하거나 '단절/비단절' 이분법에만 머무르는 한계.</td></tr>
                <tr><td style="text-align:center; font-weight:700;">2</td><td><strong>이론적 개념</strong></td><td>집합 네트워크 성과(IRN), 친족 배태성, 경계조직·링크탱크·가교자, 사람 중심 프레임워크, 내재적 유연성.</td></tr>
                <tr><td style="text-align:center; font-weight:700;">3</td><td><strong>연구목적</strong></td><td>본서 제1~16장의 SNA 성과를 대응·복구·적응 3단계로 종합하여 국제·국가 재난 정책 지침 및 연구자 행동 의제 도출.</td></tr>
                <tr><td style="text-align:center; font-weight:700;">4</td><td><strong>연구방법</strong></td><td>전 세계 재난 사례(Ch.1~16) 및 국제 정책 프레임워크(센다이, PDNA/HRNA, 미국 3차 국가기후평가 SNA)에 대한 질적 메타 종합 분석.</td></tr>
                <tr><td style="text-align:center; font-weight:700;">5</td><td><strong>연구결과</strong></td><td>대응 5대 영역(IRN, 확대친족, SNS, 사전 이해관계자, 민관시너지), 복구 5대 영역(시민사회, 친족배태성, 경계조직, 가교자), 적응 11대 영역 도출.</td></tr>
                <tr><td style="text-align:center; font-weight:700;">6</td><td><strong>핵심 발견</strong></td><td>on/off 이분법 탈피, 개별 매입이 아닌 공동체 단위 이주, 기술 채널을 넘어선 인간 기반 소통 경로, 경계조직·가교자 취약성 완화 필수.</td></tr>
                <tr><td style="text-align:center; font-weight:700;">7</td><td><strong>연구의 한계</strong></td><td>1차 실증 분석이 아닌 정책 종합 논고이며, 센다이·HRNA의 담론 변화가 실제 현장 실행으로 완전히 전환되지 못한 간극 존재.</td></tr>
                <tr><td style="text-align:center; font-weight:700;">8</td><td><strong>이론적 시사점</strong></td><td>재난 SNA를 정책 설계·평가 도구로 격상시키고, 재난 현장 연구 윤리 및 연구자 자가 네트워크 맵핑을 통한 정책 영향력 이론화.</td></tr>
                <tr><td style="text-align:center; font-weight:700;">9</td><td><strong>후속연구 시사점</strong></td><td>한국 재난관리체계 내 경계조직·HRNA·공동체 단위 이주 KPI 제도화 및 Q방법론 기반 거버넌스 인식 유형 실증.</td></tr>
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
    P1["1단계: 예방<br/>숨은 정보 노드 맵핑<br/>재난 전 윤리적 조사"] --> P2["2단계: 대비<br/>경계조직·링크탱크 지정<br/>집합 IRN 훈련 평가"]
    P2 --> P3["3단계: 대응<br/>SNS·현장 핵심정보원<br/>고립 생존자 표적 구호"]
    P3 --> P4["4단계: 복구·적응<br/>DaLA+HRNA 통합 평가<br/>공동체 단위 이주·Q환류"]
            </div>
          </div>

          <h3 class="sub-section-title">현장 맞춤형 KPI (재난관리기관 고유 70% / 경계조직·지자체 협업 30%)</h3>
          <div class="table-container">
            <table>
              <thead><tr><th>분류</th><th>단계</th><th>가중치</th><th>핵심 성과지표 (KPI)</th><th>판단 근거 (Ch.17 매핑)</th><th>법적 근거</th></tr></thead>
              <tbody>
                <tr><td><strong>고유</strong></td><td>예방</td><td style="text-align:center;">20%</td><td><strong>지역 비공식 핵심 정보 노드(인간 기반 경로) 사전 맵핑률</strong></td><td>Ch.17 §1.2("현관 어르신")·§4.6(인간 기반 소통)</td><td>재난안전법 제38조의2</td></tr>
                <tr><td><strong>고유</strong></td><td>대비</td><td style="text-align:center;">25%</td><td><strong>집합 사건대응 네트워크(IRN) 다기관 합동 평가지표 적용률</strong></td><td>Ch.17 §2.1(집합 네트워크 성과 평가, Ch.3·5)</td><td>재난안전법 제35조</td></tr>
                <tr><td><strong>고유</strong></td><td>대응</td><td style="text-align:center;">25%</td><td><strong>SNS·현장 SNA 기반 고립 생존자·핵심 정보원 식별 적기율</strong></td><td>Ch.17 §2.3(SNS 노출, Ch.7·10)·§2.5(고립 생존자)</td><td>소방기본법 제16조</td></tr>
                <tr><td><strong>협업</strong></td><td>복구</td><td style="text-align:center;">15%</td><td><strong>인간복구수요평가(HRNA)·경계조직 의견 복구계획 반영률</strong></td><td>Ch.17 §1.2(PDNA: DaLA+HRNA)·§3.3(경계조직)</td><td>재난안전법 제59조</td></tr>
                <tr><td><strong>협업</strong></td><td>적응</td><td style="text-align:center;">15%</td><td><strong>공동체 단위 이주·생계 관행 보존 정책 지침 이행률</strong></td><td>Ch.17 §4.4(공동체 단위 이주)·§4.5(농촌에 살 권리)</td><td>자연재해대책법 제46조의2</td></tr>
              </tbody>
            </table>
          </div>

          <div class="info-card">
            <div class="card-title"><i data-lucide="users"></i> 주관성 연구(Q방법론) 36개 진술문 및 4대 예상 유형 (상세 목록은 chapter17-subnote.md 참조)</div>
            <div style="font-size:0.88rem; line-height:1.75;">
              <strong>유형 1: 집합 네트워크·데이터 기반 대응 효율형</strong> — 집합 사건대응 네트워크 성과 평가, SNS 분석, 고립 생존자 표적 구호 중시.<br/>
              <strong>유형 2: 경계조직·가교 거버넌스 촉진형</strong> — 경계조직·링크탱크 육성, 가교자 취약성 보호, 연구자 네트워크 맵핑 강조.<br/>
              <strong>유형 3: 공동체 단위 이주·인권 중심 적응형</strong> — 개별 매입 반대, 공동체 단위 이주, 생계 관행·지역 지식·사람 중심 프레임워크 중시.<br/>
              <strong>유형 4: HRNA·비공식 안전망 통합 복구형</strong> — DaLA를 넘어 사회연결망 손실(HRNA) 통합 및 재난 전 윤리적 사전 조사 중시.
            </div>
          </div>
        </section>
"""

build_html(
    title="재난관리연구방법론 | Chapter 17. 재난 대응·복구·적응을 위한 SNA의 실무적·정책적 적실성",
    subtitle="Chapter 17 정밀 학술 분석",
    breadcrumb_ch="Chapter 17",
    breadcrumb_label="SNA 실무적·정책적 적실성",
    prev_href="chapter16_subnote.html",
    prev_label="이전: Ch.16 멕시코·에콰도르",
    next_href=None,
    next_label=None,
    nav_items=[
        ("sec-01", "book-open", "1. 도입 및 이분법 탈피"),
        ("sec-02", "zap", "2. 재난 대응의 네트워크"),
        ("sec-03", "git-merge", "3. 재난 복구와 경계조직"),
        ("sec-04", "globe", "4. 재난 적응 11대 정책 의제"),
        ("sec-05", "award", "5. 국제 정책 프레임워크 결론"),
        ("sec-06", "file-text", "6. 박사학위 선행연구 9단계"),
        ("sec-07", "shield-alert", "7. 현장 적용 KPI 및 Q방법론"),
    ],
    hero_tags=[
        ("tag-chapter", "Chapter 17"),
        ("tag-category", "전 장 종합 & 국제 정책"),
        ("tag-academic", "경계조직 · HRNA · 센다이 프레임워크"),
    ],
    hero_ko="재난 대응, 복구 및 적응을 위한 사회연결망 분석의 실무적·정책적 적실성",
    hero_en="The Practical and Policy Relevance of Social Network Analysis for Disaster Response, Recovery, and Adaptation",
    authors_html="""          <div class="author-item"><i data-lucide="user"></i><span><strong>Julie K. Maldonado</strong> (Livelihoods Knowledge Exchange Network, Santa Barbara, CA)</span></div>
          <div class="author-item"><i data-lucide="book"></i><span>Elsevier (2017), pp. 255–267 | DOI: 10.1016/B978-0-12-805196-2.00017-0</span></div>""",
    main_html=ch17_main,
    output_path="/Users/sg/Project/SNA/subnote/chapter17_subnote.html",
)
