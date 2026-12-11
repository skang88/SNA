# -*- coding: utf-8 -*-
import re

def load_lines(path):
    with open(path, "r", encoding="utf-8") as f:
        return [l.replace("\u00ad", "") for l in f.read().splitlines()]

def join_prose_ranges(lines, ranges, keep_hyphens=(), avg_wrap=80):
    """Join 1-indexed inclusive line ranges into paragraphs, detecting natural paragraph ends."""
    raw = []
    for s, e in ranges:
        raw.extend(lines[s - 1 : e])

    paras = []
    cur = ""
    for i, line in enumerate(raw):
        s = line.strip()
        if not s:
            if cur:
                paras.append(cur)
                cur = ""
            continue
        if not cur:
            cur = s
        elif cur.endswith("-") and not cur.endswith("—") and not cur.endswith("--"):
            lw = cur.split()[-1]
            fw = s.split()[0]
            pair = (lw + fw).lower()
            if any(kh in pair for kh in keep_hyphens):
                cur = cur + s
            else:
                cur = cur[:-1] + s
        else:
            cur = cur + " " + s

        # Heuristic for paragraph end in Elsevier single-column PDF (typical wrap ~88-105 chars):
        # If this line is short (< avg_wrap) and ends with terminal punctuation, start new paragraph.
        next_s = raw[i + 1].strip() if i + 1 < len(raw) else ""
        if (
            len(s) < avg_wrap
            and re.search(r'[\.\?\!]["”’\)\]]*\d*$', s)
            and next_s
            and re.match(r'^[A-Z“"0-9\(]', next_s)
        ):
            paras.append(re.sub(r" {2,}", " ", cur))
            cur = ""

    if cur:
        paras.append(re.sub(r" {2,}", " ", cur))
    return "\n\n".join(paras)


def marker_block(idx, title, page, img_alt, note=None, raw_text=None, caption=None):
    lines = [
        "<!-- ================================================================= -->",
        f"<!-- [스크린샷 삽입 위치 {idx}] {title} (원문 p. {page}) -->",
        "<!-- ================================================================= -->",
        f"> 📸 **[스크린샷 삽입 위치: {title} (원문 p. {page})]**  ",
    ]
    if note:
        lines.append(f"> *({note})*  ")
    lines.append(f"> `![{img_alt}](이미지파일명.png)`")
    if caption:
        lines[-1] += "  "
        lines.append(f"> *{caption}*")
    if raw_text:
        lines.extend([
            "",
            "<details>",
            f"<summary>📌 {title} 복사된 원문 텍스트 데이터 (스크린샷 삽입 전 참고용)</summary>",
            "",
            "```text",
            raw_text.strip(),
            "```",
            "</details>",
        ])
    return "\n".join(lines)


# ==============================================================================
# CHAPTER 12
# ==============================================================================
def clean_ch12():
    path = "/Users/sg/Project/SNA/subnote/chapter12-원문.md"
    L = load_lines(path)
    kh = ("disaster-related", "post-fire")

    def p(*ranges):
        return join_prose_ranges(L, ranges, keep_hyphens=kh)

    intro = p((31, 33), (38, 70)).replace("previous year,1", "previous year,[^1]").replace("children.2", "children.[^2]")
    tf_g = p((73, 75), (80, 123), (126, 169), (172, 190))
    tf_m = p((192, 213), (216, 245))
    tf_rq = p((247, 259))
    meth = p((263, 296), (305, 312))
    res_intro = p((314, 317))
    res_prior = p((319, 327))
    res_ptsd = p((329, 341), (344, 348))
    res_groups = p((350, 361), (431, 445))
    res_net1 = p((447, 449), (456, 466))
    res_net2 = p((498, 513))
    disc = p((515, 516), (519, 554))
    fut = p((556, 560), (563, 588))
    ack = p((590, 600))

    fn1 = join_prose_ranges(L, [(34, 35)], avg_wrap=200).lstrip("1").strip()
    fn2 = join_prose_ranges(L, [(76, 77)], avg_wrap=200).lstrip("2").strip()

    t12_1 = "\n".join(L[296:302])
    t12_2 = "\n".join(L[361:373])
    t12_3 = "\n".join(L[373:386])
    t12_4 = "\n".join(L[388:410])
    t12_5 = "\n".join(L[410:430])
    t12_6 = "\n".join(L[468:483])
    t12_7 = "\n".join(L[483:497])

    out = f"""# CHAPTER 12. WELL-BEING AND PARTICIPATION IN NEW SOCIAL NETWORKS FOLLOWING A DAY CARE FIRE IN HERMOSILLO, MEXICO

**Maria L. Rangel**<sup>1</sup>, **Eric C. Jones**<sup>2</sup>, **Arthur D. Murphy**<sup>3</sup>  
<sup>1</sup> *University of Texas School of Public Health, Houston, TX, United States*  
<sup>2</sup> *University of Texas Health Science Center at Houston, El Paso, TX, United States*  
<sup>3</sup> *University of North Carolina-Greensboro, Greensboro, NC, United States*  

*Social Network Analysis of Disaster Response, Recovery, and Adaptation.* http://dx.doi.org/10.1016/B978-0-12-805196-2.00012-1  
Copyright © 2017 Elsevier Inc. All rights reserved.

---

## CHAPTER OUTLINE

- **Introduction**
- **Theoretical Framework**
  - Groups Seeking Social Justice in Extreme Settings
  - Postdisaster Mental Health and Social Networks
  - Research Questions
- **Methodology**
- **Results**
  - Prior Exposure to Traumatic Events Other Than the ABC Day Care Fire
  - Total Number of PTSD Symptoms and Depression
  - Participation in Groups for Memorialization and Justice Seeking
  - Participating in the New Networks
- **Discussion**
- **Future Implications**
- **Acknowledgments**

---

## INTRODUCTION

{intro}

---

## THEORETICAL FRAMEWORK

### Groups Seeking Social Justice in Extreme Settings

{tf_g}

---

### Postdisaster Mental Health and Social Networks

{tf_m}

---

### Research Questions

{tf_rq}

---

## METHODOLOGY

{meth}

{marker_block(1, "Table 12.1 Interviewees by Child Status After the Day Care Fire", "183", "Table 12.1: Interviewees by Child Status After the Day Care Fire", raw_text=t12_1)}

---

## RESULTS

{res_intro}

### Prior Exposure to Traumatic Events Other Than the ABC Day Care Fire

{res_prior}

---

### Total Number of PTSD Symptoms and Depression

{res_ptsd}

{marker_block(2, "Table 12.2 Number of Posttraumatic Stress Symptoms for Parents and Caretakers by Child Outcome", "185", "Table 12.2: Number of Posttraumatic Stress Symptoms by Child Outcome", raw_text=t12_2)}

{marker_block(3, "Table 12.3 Depression Score for Parents and Caretakers by Child Outcome", "185", "Table 12.3: Depression Score by Child Outcome", raw_text=t12_3)}

---

### Participation in Groups for Memorialization and Justice Seeking

{res_groups}

{marker_block(4, "Table 12.4 Posttraumatic Stress by Named Group Membership", "186", "Table 12.4: Posttraumatic Stress by Named Group Membership", raw_text=t12_4)}

{marker_block(5, "Table 12.5 Depression by Named Group Membership", "186", "Table 12.5: Depression by Named Group Membership", raw_text=t12_5)}

---

### Participating in the New Networks

{marker_block(6, "FIGURE 12.1 ABC Network at Time 2 (20–23 months after fire)", "187", "FIGURE 12.1: ABC Network at Time 2", caption="FIGURE 12.1 ABC Network at Time 2 (20–23 months after fire). Four clusters (two large, two small) are easily identifiable by the color-shape combination for each individual in the network.")}

{res_net1}

{marker_block(7, "Table 12.6 Average Number of Posttraumatic Stress Symptoms by Network Cluster", "188", "Table 12.6: Average Number of Posttraumatic Stress Symptoms by Network Cluster", raw_text=t12_6)}

{marker_block(8, "Table 12.7 Average Depression Score by Network Cluster", "188", "Table 12.7: Average Depression Score by Network Cluster", raw_text=t12_7)}

{res_net2}

---

## DISCUSSION

{disc}

---

## FUTURE IMPLICATIONS

{fut}

---

## ACKNOWLEDGMENTS

{ack}

---

### FOOTNOTES

[^1]: {fn1}

[^2]: {fn2}
"""
    with open(path, "w", encoding="utf-8") as f:
        f.write(out)
    print(f"Cleaned Ch.12 -> {path} ({len(out)} chars)")


# ==============================================================================
# CHAPTER 13
# ==============================================================================
def clean_ch13():
    path = "/Users/sg/Project/SNA/subnote/chapter13-원문.md"
    L = load_lines(path)
    kh = ()

    def p(*ranges):
        return join_prose_ranges(L, ranges, keep_hyphens=kh)

    star_note = join_prose_ranges(L, [(15, 19)], avg_wrap=200).lstrip("*").strip()
    intro = p((11, 14), (41, 63))
    career = p((65, 82), (85, 92))
    risk_broader = p((94, 126), (129, 152))
    methods = p((154, 170), (216, 226))
    res_intro = p((228, 231), (234, 240))
    res_risk = p((242, 259))
    res_nann = p((261, 273), (276, 290))
    res_herd = p((292, 317))
    res_var = p((321, 347))
    res_eff = p((379, 422))
    res_eng = p((478, 519), (522, 526))
    disc_intro = p((528, 540))
    disc_study = p((542, 561), (564, 572))
    disc_rights = p((574, 592))
    disc_dyn = p((594, 604), (607, 617))
    disc_strat = p((619, 641))
    concl = p((643, 645), (648, 655))

    t13_1 = "\n".join(L[172:215])
    t13_2 = "\n".join(L[347:375])
    t13_3 = "\n".join(L[422:474])

    out = f"""# CHAPTER 13. NETWORKS AND HAZARD ADAPTATION AMONG WEST AFRICAN PASTORALISTS*

**Mark Moritz**  
*The Ohio State University, Columbus, OH, United States*  

*Social Network Analysis of Disaster Response, Recovery, and Adaptation.* http://dx.doi.org/10.1016/B978-0-12-805196-2.00013-3  
Copyright © 2017 Elsevier Inc. All rights reserved.

*\\*{star_note}*

---

## CHAPTER OUTLINE

- **Introduction**
- **The Human Career of an African Herdsman**
- **Livestock Transfers and Risk Management in Broader Social Networks**
- **Methods**
- **Results**
  - Risk Assessment
  - The Complexity of *Nannganaaye* Transfers
  - Herding Contracts in a Social Context
  - Social Influences on Variation in Transfers Between Communities
  - The Effectiveness of Transfers as Risk Management
  - Pastoralists’ Social Engagement in Livestock Transfers
- **Discussion**
  - Studying Support Networks
  - Social Networks and the Transfers of Rights
  - Dynamics of Herd Growth
  - Strategic Decisions in the Pursuit of a Human Career
- **Conclusion**

---

## INTRODUCTION

{intro}

---

## THE HUMAN CAREER OF AN AFRICAN HERDSMAN

{career}

---

## LIVESTOCK TRANSFERS AND RISK MANAGEMENT IN BROADER SOCIAL NETWORKS

{risk_broader}

---

## METHODS

{methods}

{marker_block(1, "Table 13.1 Characteristics of the Three Communities, 2000–2001", "197", "Table 13.1: Characteristics of the Three Communities, 2000–2001", raw_text=t13_1)}

---

## RESULTS

{res_intro}

### Risk Assessment

{res_risk}

---

### The Complexity of *Nannganaaye* Transfers

{res_nann}

---

### Herding Contracts in a Social Context

{res_herd}

---

### Social Influences on Variation in Transfers Between Communities

{res_var}

{marker_block(2, "Table 13.2 Number of Livestock Transfers by Category in Three Communities, 2000–2001", "200", "Table 13.2: Number of Livestock Transfers by Category in Three Communities, 2000–2001", raw_text=t13_2)}

---

### The Effectiveness of Transfers as Risk Management

{res_eff}

{marker_block(3, "Table 13.3 Transfers Received, Herd Size, and Consumers per Household in Three Communities, 2000–2001", "202", "Table 13.3: Transfers Received, Herd Size, and Consumers per Household in Three Communities, 2000–2001", raw_text=t13_3)}

---

### Pastoralists’ Social Engagement in Livestock Transfers

{res_eng}

---

## DISCUSSION

{disc_intro}

### Studying Support Networks

{disc_study}

---

### Social Networks and the Transfers of Rights

{disc_rights}

---

### Dynamics of Herd Growth

{disc_dyn}

---

### Strategic Decisions in the Pursuit of a Human Career

{disc_strat}

---

## CONCLUSION

{concl}
"""
    with open(path, "w", encoding="utf-8") as f:
        f.write(out)
    print(f"Cleaned Ch.13 -> {path} ({len(out)} chars)")


# ==============================================================================
# CHAPTER 14
# ==============================================================================
def clean_ch14():
    path = "/Users/sg/Project/SNA/subnote/chapter14-원문.md"
    L = load_lines(path)
    kh = ("disaster-specific", "network-based", "group-based", "vanua-yavusa", "f$-1390")

    def p(*ranges):
        return join_prose_ranges(L, ranges, keep_hyphens=kh)

    intro = p((33, 36), (39, 82), (85, 105))
    study_area = p((108, 123)).replace("villages.1", "villages.[^1]").replace("Fijians.1", "Fijians.[^1]")
    disaster_aid = p((130, 140), (170, 182)).replace("nonvictims.2", "nonvictims.[^2]").replace("damage2", "damage[^2]")
    illness = p((184, 192))
    groups = p((195, 204), (210, 224))
    transfer_data = p((226, 240))
    net_vs_grp = p((242, 250), (295, 301))
    disagg = p((303, 306), (309, 327))
    emp_intro = p((329, 331))
    econ_before = p((333, 333))
    econ_after = p((335, 350), (353, 361)).replace("si = 0", "*s*<sub>*i*</sub> = 0").replace("si = 1", "*s*<sub>*i*</sub> = 1")
    whose_ill = p((362, 377), (405, 411))
    net_grp_head = p((414, 418), (455, 464))
    disagg_head = p((466, 488))
    non_head = p((490, 491), (496, 498))
    housing_eff = p((500, 501), (547, 558))
    disc = p((560, 587), (622, 629))
    ack = p((631, 636))

    # Extract footnotes 1..6 cleanly
    fn1 = join_prose_ranges(L, [(124, 126)], avg_wrap=200).lstrip("1").strip()
    fn2 = join_prose_ranges(L, [(141, 142)], avg_wrap=200).lstrip("2").strip()
    fn3 = join_prose_ranges(L, [(205, 205)], avg_wrap=200).lstrip("3").strip()
    fn4 = join_prose_ranges(L, [(206, 207)], avg_wrap=200).lstrip("4").strip()
    fn5 = join_prose_ranges(L, [(251, 252)], avg_wrap=200).lstrip("5").strip()
    fn6 = join_prose_ranges(L, [(492, 493)], avg_wrap=200).lstrip("6").strip()

    # Convert inline footnote numbers (1..6) in Ch14 text safely where attached to sentence end
    def attach_fn(txt, n):
        return re.sub(rf"([\.\?\!\)]){n}(?=\s|$)", rf"\1[^{n}]", txt, count=1)

    study_area = attach_fn(study_area, 1)
    disaster_aid = attach_fn(disaster_aid, 2)
    groups = attach_fn(groups, 3)
    groups = attach_fn(groups, 4)
    net_vs_grp = attach_fn(net_vs_grp, 5)
    non_head = attach_fn(non_head, 6)

    t14_1 = "\n".join(L[142:167])
    t14_2 = "\n".join(L[254:294])
    t14_3 = "\n".join(L[377:402])
    t14_4 = "\n".join(L[418:452])
    t14_5 = "\n".join(L[501:544])
    t14_a1 = "\n".join(L[589:621])

    out = f"""# CHAPTER 14. CYCLONES ALTER RISK SHARING AGAINST ILLNESS THROUGH NETWORKS AND GROUPS: EVIDENCE FROM FIJI

**Yoshito Takasaki**  
*University of Tokyo, Tokyo, Japan*  

*Social Network Analysis of Disaster Response, Recovery, and Adaptation.* http://dx.doi.org/10.1016/B978-0-12-805196-2.00014-5  
Copyright © 2017 Elsevier Inc. All rights reserved.

---

## CHAPTER OUTLINE

- **Introduction**
- **Data, Disaster, and Health**
  - Study Area and Data
  - Disaster and Aid
  - Illness
- **Household Private Transfers**
  - Groups
  - Transfer Data
  - Network-Based Versus Group-Based Transfers
  - Disaggregated Transfers
- **Empirical Analysis**
  - Econometric Specification
  - Whose Illness?
  - Network-Based Versus Group-Based Transfers Against Illness of a Household Head
  - Disaggregated Transfers Against Illness of a Household Head
  - Illness of a Non Head of Household
  - Effects of Housing Damage
- **Discussion and Conclusions**
- **Acknowledgments**

---

## INTRODUCTION

{intro}

---

## DATA, DISASTER, AND HEALTH

### Study Area and Data

{study_area}

---

### Disaster and Aid

{disaster_aid}

{marker_block(1, "Table 14.1 Household Means and Standard Deviations (SD) of Shocks and Characteristics", "212", "Table 14.1: Household Means and Standard Deviations (SD) of Shocks and Characteristics", raw_text=t14_1)}

---

### Illness

{illness}

---

## HOUSEHOLD PRIVATE TRANSFERS

### Groups

{groups}

---

### Transfer Data

{transfer_data}

---

### Network-Based Versus Group-Based Transfers

{net_vs_grp}

{marker_block(2, "Table 14.2 Household Annual Private Transfers", "215", "Table 14.2: Household Annual Private Transfers", raw_text=t14_2)}

---

### Disaggregated Transfers

{disagg}

---

## EMPIRICAL ANALYSIS

{emp_intro}

### Econometric Specification

{econ_before}

{marker_block(3, "Equation (14.1) Transfer Estimation Equation", "216", "Equation 14.1: Transfer Estimation Equation", note="원문에서 수식 이미지로 복사되어 누락된 식 (14.1) 자리입니다. 교재 p. 216의 수식 스크린샷을 넣어 주세요.")}

{econ_after}

---

### Whose Illness?

{whose_ill}

{marker_block(4, "Table 14.3 Effects of Illness on Net Total Household Transfers Received - Whose Illness", "217", "Table 14.3: Effects of Illness on Net Total Household Transfers Received - Whose Illness", raw_text=t14_3)}

---

### Network-Based Versus Group-Based Transfers Against Illness of a Household Head

{net_grp_head}

{marker_block(5, "Table 14.4 Effects of Illness of Household Head and Housing Damage - Network-Based and Group-Based Transfers Received and Given", "218", "Table 14.4: Effects of Illness of Household Head and Housing Damage - Network-Based and Group-Based Transfers", raw_text=t14_4)}

---

### Disaggregated Transfers Against Illness of a Household Head

{disagg_head}

---

### Illness of a Non Head of Household

{non_head}

---

### Effects of Housing Damage

{housing_eff}

{marker_block(6, "Table 14.5 Effects of Illness of Household Head and Housing Damage on Net Transfers Received - Disaggregated Networks and Groups", "220", "Table 14.5: Effects of Illness and Housing Damage - Disaggregated Networks and Groups", raw_text=t14_5)}

---

## DISCUSSION AND CONCLUSIONS

{disc}

{marker_block(7, "Table 14.A1 Full Estimation Results for Net Total Household Transfers Received", "222", "Table 14.A1: Full Estimation Results for Net Total Household Transfers Received", raw_text=t14_a1)}

---

## ACKNOWLEDGMENTS

{ack}

---

### FOOTNOTES

[^1]: {fn1}

[^2]: {fn2}

[^3]: {fn3}

[^4]: {fn4}

[^5]: {fn5}

[^6]: {fn6}
"""
    with open(path, "w", encoding="utf-8") as f:
        f.write(out)
    print(f"Cleaned Ch.14 -> {path} ({len(out)} chars)")


if __name__ == "__main__":
    clean_ch12()
    clean_ch13()
    clean_ch14()
