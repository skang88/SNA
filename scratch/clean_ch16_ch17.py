# -*- coding: utf-8 -*-
import re

def load_lines(path):
    with open(path, "r", encoding="utf-8") as f:
        return [line.replace("\u00ad", "") for line in f.read().splitlines()]

def join_lines(lines, ranges, keep_hyphens=()):
    """Join 1-indexed inclusive line ranges into a clean single paragraph."""
    raw = []
    for start, end in ranges:
        raw.extend(lines[start - 1 : end])
    out = ""
    for line in raw:
        s = line.strip()
        if not s:
            continue
        if not out:
            out = s
        elif out.endswith("-") and not out.endswith("—") and not out.endswith("--"):
            last_word = out.split()[-1]
            first_word = s.split()[0]
            pair = f"{last_word}{first_word}".lower()
            if any(kh in pair for kh in keep_hyphens):
                out = out + s
            else:
                out = out[:-1] + s
        else:
            out = out + " " + s
    # normalize multiple spaces
    out = re.sub(r" {2,}", " ", out)
    return out


# ==============================================================================
# CHAPTER 16
# ==============================================================================
def clean_ch16():
    path = "/Users/sg/Project/SNA/subnote/chapter16-원문.md"
    L = load_lines(path)
    kh = ("disaster-prone",)

    def p(*ranges):
        return join_lines(L, ranges, keep_hyphens=kh)

    # Fix inline footnote markers and R = 0.483 spacing
    p_san_pedro = p((148, 161)).replace("milpa agriculture.1", "milpa agriculture.[^1]")
    p_penipe_viejo = p((184, 186), (194, 197)).replace("Penipe Viejo2", "Penipe Viejo[^2]")
    p_dep1 = p((223, 224), (239, 243)).replace("posttraumatic stress.3", "posttraumatic stress.[^3]")
    p_dep2 = p((244, 248)).replace("R = 0.483,", "*R* = 0.483,").replace("p<.005", "*p* < .005")
    p_res6 = p((335, 341)).replace("independent variable.4", "independent variable.[^4]").replace("r2", "r<sup>2</sup>")

    fn1 = p((187, 188)).lstrip("1").strip()
    fn2 = p((189, 191)).lstrip("2").strip()
    fn3 = p((279, 280)).lstrip("3").strip()
    fn4 = p((347, 352)).lstrip("4").strip()

    # Raw text blocks for sparse Tables 16.9, 16.10, 16.11
    t16_9_raw = "\n".join(L[435:445])
    t16_10_raw = "\n".join(L[445:455])
    t16_11_raw = "\n".join(L[484:499])

    out = f"""# CHAPTER 16. PERSONAL NETWORKS AND LONG-TERM GENDERED POSTDISASTER WELL-BEING IN MEXICO AND ECUADOR

**Graham A. Tobin**<sup>1</sup>, **Christopher McCarty**<sup>2</sup>, **Arthur D. Murphy**<sup>3</sup>, **Linda M. Whiteford**<sup>1</sup>, **Eric C. Jones**<sup>4</sup>  
<sup>1</sup> *University of South Florida, Tampa, FL, United States*  
<sup>2</sup> *University of Florida, Gainesville, FL, United States*  
<sup>3</sup> *University of North Carolina-Greensboro, Greensboro, NC, United States*  
<sup>4</sup> *University of Texas Health Science Center at Houston, El Paso, TX, United States*  

*Social Network Analysis of Disaster Response, Recovery, and Adaptation.* http://dx.doi.org/10.1016/B978-0-12-805196-2.00016-9  
Copyright © 2017 Elsevier Inc. All rights reserved.

---

## CHAPTER OUTLINE

- **Introduction**
- **Gendered Facets of Postdisaster Mental Health and Social Support**
- **Research Design and Context**
  - Sites and Sampling
  - Dependent Variables
  - Independent Variables
- **Results**
  - Test of Gender Differences in Reported Symptoms of Depression and Posttraumatic Stress
  - Test of Differences Based on Personal Network Characteristics
- **Discussion and Conclusions**
- **Acknowledgments**

---

## INTRODUCTION

{p((27, 36), (39, 42))}

{p((43, 51))}

---

## GENDERED FACETS OF POSTDISASTER MENTAL HEALTH AND SOCIAL SUPPORT

{p((54, 61))}

{p((62, 72))}

{p((73, 77))}

{p((78, 80), (83, 85))}

{p((86, 99))}

{p((100, 109))}

{p((110, 116))}

---

## RESEARCH DESIGN AND CONTEXT

### Sites and Sampling

{p((119, 124))}

<!-- ================================================================= -->
<!-- [스크린샷 삽입 위치 1] Table 16.1 (원문 p. 242)                     -->
<!-- ================================================================= -->
> 📸 **[스크린샷 삽입 위치: Table 16.1 Study Sites and Characteristics (원문 p. 242)]**  
> `![Table 16.1: Study Sites and Characteristics](이미지파일명.png)`

### Table 16.1 Study Sites and Characteristics

| Site | Impact | Settlement Pattern | Population | Last Evacuation (years) |
| :--- | :--- | :--- | :---: | :---: |
| **Mexico** | | | | |
| San Pedro | Evacuated (ash, explosions) | Rural village | 3512 | 7 |
| Ayotzingo | Resettled (landslide) | Urban neighborhood | 1609 | 9 |
| **Ecuador** | | | | |
| Penipe Viejo | Continued ashfall | Urban village | 710 | NA |
| Penipe Nuevo | Resettled (ash) | Rural village | 1405 | 3 |
| Pusuca | Resettled (lahars, explosions) | Rural village | 161 | 3 |
| Pillate | Evacuated, continued ashfall | Rural village | 193 | 3 |
| San Juan | Evacuated, continued ashfall | Rural village | 172 | 3 |

*Adapted from Jones, E. C., Faas, A. J., Murphy, A. D., Tobin, G. A., Whiteford, L. M., & McCarty, C. (2013). Cross-cultural and site-based influences on demographic, well-being, and social network predictors of risk perception in hazard and disaster settings in Ecuador and Mexico. Human Nature, 24, 5–32.*

<!-- ================================================================= -->
<!-- [스크린샷 삽입 위치 2] Figure 16.1 (원문 p. 242)                    -->
<!-- ================================================================= -->
> 📸 **[스크린샷 삽입 위치: FIGURE 16.1 (원문 p. 242)]**  
> `![FIGURE 16.1: Images from the Ecuador and Mexico field sites](이미지파일명.png)`  
> *FIGURE 16.1 Images from the Ecuador and Mexico field sites.*

{p_san_pedro}

{p((162, 170))}

{p((171, 183))}

{p_penipe_viejo}

{p((198, 208))}

{p((209, 214))}

{p((215, 221))}

---

### Dependent Variables

{p_dep1}

{p_dep2}

<!-- ================================================================= -->
<!-- [스크린샷 삽입 위치 3] Table 16.2 (원문 p. 244)                     -->
<!-- ================================================================= -->
> 📸 **[스크린샷 삽입 위치: Table 16.2 Sample Sizes for Dependent Variables, by Site (원문 p. 244)]**  
> `![Table 16.2: Sample Sizes for Dependent Variables, by Site](이미지파일명.png)`

### Table 16.2 Sample Sizes for Dependent Variables, by Site

| Site | Posttraumatic Stress Symptom Sample Size | Depression Symptom Sample Size |
| :--- | :---: | :---: |
| San Pedro | 12 | 58 |
| Ayotzingo | 114 | 139 |
| Penipe Viejo | 26 | 46 |
| Penipe Nuevo | 86 | 99 |
| Pusuca | 37 | 40 |
| Pillate | 36 | 48 |
| San Juan | 21 | 30 |

---

### Independent Variables

{p((250, 263))}

1. {p((264, 268)).lstrip("1.").strip()}
2. {p((269, 272)).lstrip("2.").strip()}
3. {p((273, 278)).lstrip("3.").strip()}

---

## RESULTS

### Test of Gender Differences in Reported Symptoms of Depression and Posttraumatic Stress

{p((286, 296))}

{p((297, 299))}

{p((300, 305))}

<!-- ================================================================= -->
<!-- [스크린샷 삽입 위치 4] Table 16.3 (원문 p. 246)                     -->
<!-- ================================================================= -->
> 📸 **[스크린샷 삽입 위치: Table 16.3 Percentages of Men and Women Experiencing Higher Level of Stress or Depression Symptoms (원문 p. 246)]**  
> `![Table 16.3: Percentages of Men and Women Experiencing Higher Level of Stress or Depression Symptoms](이미지파일명.png)`

### Table 16.3 Percentages of Men and Women Experiencing Higher Level of Stress or Depression Symptoms

| Site (Country) | Posttraumatic Stress (8 or More of 17 Symptoms): Men | Posttraumatic Stress (8 or More of 17 Symptoms): Women | Depression (9 or More of 40 Points): Men | Depression (9 or More of 40 Points): Women |
| :--- | :---: | :---: | :---: | :---: |
| San Pedro (MX) | 13 | 17 | 19 | 38 |
| Ayotzingo (MX) | 34+ | 51+ | 29\*\*\* | 60\*\*\* |
| Penipe Viejo (EC) | 24 | 22 | 47 | 44 |
| Penipe Nuevo (EC) | 53 | 65 | 56+ | 70+ |
| Pusuca (EC) | 59 | 61 | 59+ | 83+ |
| Pillate (EC) | 31 | 50 | 12\*\* | 46\*\* |
| San Juan (EC) | 63 | 71 | 75 | 50 |

*For gendered difference +p < .1, \*p < .05, \*\*p < .01, \*\*\*p < .001.*

<!-- ================================================================= -->
<!-- [스크린샷 삽입 위치 5] Table 16.4 (원문 p. 247)                     -->
<!-- ================================================================= -->
> 📸 **[스크린샷 삽입 위치: Table 16.4 Differences in Scales by Gender (원문 p. 247)]**  
> `![Table 16.4: Differences in Scales by Gender](이미지파일명.png)`

### Table 16.4 Differences in Scales by Gender

| Scale | Possible Range | Exhibited | Men | Women | Difference |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Posttraumatic stress | 0–17 | 0–17 | 7.4 | 8.3 | *p* = .067 |
| Depression | 0–40 | 0–37 | 8.7 | 11.9 | *p* = .000 |

{p((306, 308), (326, 328))}

{p((329, 334))}

{p_res6}

{p((342, 346), (419, 420))}

<!-- ================================================================= -->
<!-- [스크린샷 삽입 위치 6] Table 16.5 (원문 p. 248)                     -->
<!-- ================================================================= -->
> 📸 **[스크린샷 삽입 위치: Table 16.5 T-tests Between Women and Men for Number of Mental Health Symptoms, by Site (원문 p. 248)]**  
> `![Table 16.5: T-tests Between Women and Men for Number of Mental Health Symptoms, by Site](이미지파일명.png)`

### Table 16.5 T-tests Between Women and Men for Number of Mental Health Symptoms, by Site

| Site (Country) | Posttraumatic Stress Symptoms Mean (SD): Men | Posttraumatic Stress Symptoms Mean (SD): Women | Depression Symptoms Scale Mean (SD): Men | Depression Symptoms Scale Mean (SD): Women |
| :--- | :---: | :---: | :---: | :---: |
| San Pedro (MX) | 7.5 (2.6) | 5.4 (5.6) | 13.1 (3.3) | 15.0 (4.6) |
| Ayotzingo (MX) | 5.5 (4.2)\* | 8.0 (4.3)\* | 15.0 (3.6)\*\* | 17.5 (5.8)\*\* |
| Penipe Viejo (EC) | 5.6 (2.0) | 5.6 (3.0) | 9.2 (8.3) | 9.7 (7.2) |
| Penipe Nuevo (EC) | 8.5 (4.5) | 9.0 (3.8) | 10.4 (6.9)\* | 14.9 (9.6)\* |
| Pusuca (EC) | 8.7 (3.4) | 9.0 (3.8) | 10.7 (6.1)\* | 15.4 (8.1)\* |
| Pillate (EC) | 6.0 (4.0)\* | 8.6 (4.0)\* | 4.6 (4.3)\*\* | 8.4 (4.4)\*\* |
| San Juan (EC) | 10.8 (3.9) | 11.9 (4.0) | 15.6 (9.5) | 13.6 (10.3) |

*\*Significant at p < .05 level. \*\*Significant at p < .005 level.*

<!-- ================================================================= -->
<!-- [스크린샷 삽입 위치 7] Table 16.6 (원문 p. 248)                     -->
<!-- ================================================================= -->
> 📸 **[스크린샷 삽입 위치: Table 16.6 Differences in Mental Health for Sites of Different Levels of Impact, by Gender (원문 p. 248)]**  
> `![Table 16.6: Differences in Mental Health for Sites of Different Levels of Impact, by Gender](이미지파일명.png)`

### Table 16.6 Differences in Mental Health for Sites of Different Levels of Impact, by Gender

| Site | Posttraumatic Stress Symptoms Mean (SD): Men | Posttraumatic Stress Symptoms Mean (SD): Women | Depression Symptoms Mean (SD): Men | Depression Symptoms Mean (SD): Women |
| :--- | :---: | :---: | :---: | :---: |
| Low-impact sites | 6.1 (2.3) | 5.5 (3.9) | 7.3 (6.9) | 8.5 (6.6) |
| High-impact sites | 7.6 (4.3)\* | 8.7 (4.1)\* | 9.1 (7.4)\*\* | 12.8 (8.7)\*\* |

*\*Significant at p < .05 level. \*\*Significant at p < .005 level.*

<!-- ================================================================= -->
<!-- [스크린샷 삽입 위치 8] Table 16.7 (원문 p. 248)                     -->
<!-- ================================================================= -->
> 📸 **[스크린샷 삽입 위치: Table 16.7 Gender Effect Size by Level of Impact: Cohen’s d and r² (원문 p. 248)]**  
> `![Table 16.7: Gender Effect Size by Level of Impact](이미지파일명.png)`

### Table 16.7 Gender Effect Size by Level of Impact: Cohen’s *d* and *r*<sup>2</sup>

| Site | Posttraumatic Stress: Cohen’s *d* | Posttraumatic Stress: *r*<sup>2</sup> | Depression: Cohen’s *d* | Depression: *r*<sup>2</sup> |
| :--- | :---: | :---: | :---: | :---: |
| Low-impact sites | 0.20 | 0.01 | −0.10 | 0.002 |
| High-impact sites | −0.26 | 0.02 | −0.48 | 0.05 |

<!-- ================================================================= -->
<!-- [스크린샷 삽입 위치 9] Table 16.8 (원문 p. 248)                     -->
<!-- ================================================================= -->
> 📸 **[스크린샷 삽입 위치: Table 16.8 Gender Effect Size by Site: Cohen’s d and r² (원문 p. 248 — 원문 회색 음영 셀 확인용 스크린샷 권장)]**  
> `![Table 16.8: Gender Effect Size by Site](이미지파일명.png)`

### Table 16.8 Gender Effect Size by Site: Cohen’s *d* and *r*<sup>2</sup>

| Site (Country) | Posttraumatic Stress: Cohen’s *d* | Posttraumatic Stress: *r*<sup>2</sup> | Depression: Cohen’s *d* | Depression: *r*<sup>2</sup> |
| :--- | :---: | :---: | :---: | :---: |
| San Pedro (MX) | 0.48 | 0.05 | −0.47 | 0.05 |
| Ayotzingo (MX) | 0.59 | 0.08 | −0.52 | 0.06 |
| Penipe Viejo (EC) | na | na | −0.06 | <0.01 |
| Penipe Nuevo (EC) | −0.12 | <0.01 | −0.54 | 0.07 |
| Pusuca (EC) | −0.08 | <0.01 | −0.66 | 0.10 |
| Pillate (EC) | −0.65 | 0.10 | −0.87 | 0.16 |
| San Juan (EC) | −0.28 | 0.02 | 0.20 | 0.01 |

---

### Test of Differences Based on Personal Network Characteristics

{p((422, 429))}

{p((430, 435), (458, 460))}

<!-- ================================================================= -->
<!-- [스크린샷 삽입 위치 10] Table 16.9 (원문 p. 249)                    -->
<!-- ================================================================= -->
> 📸 **[스크린샷 삽입 위치: Table 16.9 Correlation of Depression and Posttraumatic Stress With Personal Network Composition, by Impact and Gender (원문 p. 249 — 빈 셀이 많은 상관계수 표이므로 스크린샷 필수)]**  
> `![Table 16.9: Correlation With Personal Network Composition](이미지파일명.png)`

<details>
<summary>📌 Table 16.9 복사된 원문 텍스트 데이터 (스크린샷 삽입 전 참고용)</summary>

```text
{t16_9_raw}
```
</details>

{p((461, 465))}

<!-- ================================================================= -->
<!-- [스크린샷 삽입 위치 11] Table 16.10 (원문 p. 249)                   -->
<!-- ================================================================= -->
> 📸 **[스크린샷 삽입 위치: Table 16.10 Correlation of Depression and Posttraumatic Stress With Personal Network Support, by Impact and Gender (원문 p. 249 — 빈 셀이 많은 상관계수 표이므로 스크린샷 필수)]**  
> `![Table 16.10: Correlation With Personal Network Support](이미지파일명.png)`

<details>
<summary>📌 Table 16.10 복사된 원문 텍스트 데이터 (스크린샷 삽입 전 참고용)</summary>

```text
{t16_10_raw}
```
</details>

{p((466, 470))}

<!-- ================================================================= -->
<!-- [스크린샷 삽입 위치 12] Table 16.11 (원문 p. 250)                   -->
<!-- ================================================================= -->
> 📸 **[스크린샷 삽입 위치: Table 16.11 Correlation of Depression and Posttraumatic Stress With Personal Network Structure, by Impact and Gender (원문 p. 250 — 빈 셀이 많은 상관계수 표이므로 스크린샷 필수)]**  
> `![Table 16.11: Correlation With Personal Network Structure](이미지파일명.png)`

<details>
<summary>📌 Table 16.11 복사된 원문 텍스트 데이터 (스크린샷 삽입 전 참고용)</summary>

```text
{t16_11_raw}
```
</details>

---

## DISCUSSION AND CONCLUSIONS

{p((472, 477))}

1. {p((478, 484)).lstrip("1.").strip()}
2. {p((502, 510)).lstrip("2.").strip()}
3. {p((511, 516)).lstrip("3.").strip()}

{p((517, 523))}

{p((524, 533))}

{p((534, 539))}

{p((540, 544), (547, 552))}

---

## ACKNOWLEDGMENTS

{p((554, 557))}

---

### FOOTNOTES

[^1]: {fn1}

[^2]: {fn2}

[^3]: {fn3}

[^4]: {fn4}

| Effect Size (Cohen’s *d*) | Where 50th Percentile of Sample 1 Meets Sample 2 (%) | Nonoverlap in Distributions (%) |
| :---: | :---: | :---: |
| 0.8 | 79 | 47.4 |
| 0.5 | 69 | 33.0 |
| 0.2 | 58 | 14.7 |
| 0.0 | 50 | 0 |
"""
    with open(path, "w", encoding="utf-8") as f:
        f.write(out)
    print(f"Cleaned Chapter 16 -> {path} ({len(out)} chars)")


# ==============================================================================
# CHAPTER 17
# ==============================================================================
def clean_ch17():
    path = "/Users/sg/Project/SNA/subnote/chapter17-원문.md"
    L = load_lines(path)
    kh = ("well-articulated",)

    def p(*ranges):
        return join_lines(L, ranges, keep_hyphens=kh)

    out = f"""# CHAPTER 17. THE PRACTICAL AND POLICY RELEVANCE OF SOCIAL NETWORK ANALYSIS FOR DISASTER RESPONSE, RECOVERY, AND ADAPTATION

**Julie K. Maldonado**  
*Livelihoods Knowledge Exchange Network, Santa Barbara, CA, United States*  

*Social Network Analysis of Disaster Response, Recovery, and Adaptation.* http://dx.doi.org/10.1016/B978-0-12-805196-2.00017-0  
Copyright © 2017 Elsevier Inc. All rights reserved.

---

## CHAPTER OUTLINE

- **Social Network Analysis in the Disaster Context: Informing Policy and Practice**
- **Networks in Disaster Response**
  - Interorganizational Collaboration and Assessing the Collective Network
  - Extended Kin as a Social Support Mechanism
  - Social Media Communication to Expose Key Sources
  - Importance of Preexisting Relationships and Local Stakeholder Networks
  - Capturing Public–Private Synergies
- **Networks in Disaster Recovery**
  - Postdisaster Support Networks and Civil Society
  - Kin Embeddedness as a Social Support Mechanism for Postdisaster Recovery
  - Boundary Organizations to Facilitate Collaboration
  - Intersections of Boundary Organizations and Bridging Actors
  - Role of Bridgers to Create Diversity in the Network
- **Networks in Hazard Adaptation**
  - Emergent Effects of Risk Management and Hazard Adaptation
  - Built-in Flexibility to Reduce Social Disparities
  - Understanding the Drivers of Relocation
  - Reconstructing Human Networks
  - Sustainable Community Development-Focused Relocation
  - Community-Wide Relocation Support
  - Addressing the Social Roots of Disasters to Stem Further Displacement
  - Support for Continuing and Reestablishing Subsistence Practices
  - Inclusion of Diverse Types of Knowledge
  - More Effective Communication and Information Pathways
  - Effective Flow of Information and Resources to Reduce Disaster Risk
- **Conclusions: Guidance for International Policy Frameworks on Disasters**

---

{p((41, 54))}

{p((55, 65))}

{p((66, 74))}

{p((75, 83))}

---

## SOCIAL NETWORK ANALYSIS IN THE DISASTER CONTEXT: INFORMING POLICY AND PRACTICE

{p((88, 102))}

{p((103, 119))}

{p((120, 127), (129, 137))}

{p((138, 150))}

{p((151, 162))}

{p((163, 171))}

---

## NETWORKS IN DISASTER RESPONSE

### Interorganizational Collaboration and Assessing the Collective Network

{p((177, 187))}

{p((188, 198))}

---

### Extended Kin as a Social Support Mechanism

{p((200, 206))}

---

### Social Media Communication to Expose Key Sources

{p((208, 211), (213, 217))}

---

### Importance of Preexisting Relationships and Local Stakeholder Networks

{p((220, 228))}

---

### Capturing Public–Private Synergies

{p((230, 234))}

---

## NETWORKS IN DISASTER RECOVERY

### Postdisaster Support Networks and Civil Society

{p((237, 245))}

{p((246, 249), (252, 255))}

---

### Kin Embeddedness as a Social Support Mechanism for Postdisaster Recovery

{p((258, 267))}

{p((268, 280))}

{p((281, 287))}

{p((288, 293))}

---

### Boundary Organizations to Facilitate Collaboration

{p((296, 308))}

{p((309, 318))}

---

### Intersections of Boundary Organizations and Bridging Actors

{p((320, 329))}

---

### Role of Bridgers to Create Diversity in the Network

{p((331, 334), (337, 341))}

{p((342, 353))}

---

## NETWORKS IN HAZARD ADAPTATION

### Emergent Effects of Risk Management and Hazard Adaptation

{p((356, 368))}

---

### Built-in Flexibility to Reduce Social Disparities

{p((370, 375), (377, 382))}

---

### Understanding the Drivers of Relocation

{p((384, 390))}

{p((391, 398))}

---

### Reconstructing Human Networks

{p((400, 408))}

---

### Sustainable Community Development-Focused Relocation

{p((410, 415), (418, 423))}

---

### Community-Wide Relocation Support

{p((425, 432))}

---

### Addressing the Social Roots of Disasters to Stem Further Displacement

{p((435, 444))}

---

### Support for Continuing and Reestablishing Subsistence Practices

{p((446, 451))}

---

### Inclusion of Diverse Types of Knowledge

{p((453, 454), (456, 461))}

---

### More Effective Communication and Information Pathways

{p((463, 473))}

---

### Effective Flow of Information and Resources to Reduce Disaster Risk

{p((475, 487))}

---

## CONCLUSIONS: GUIDANCE FOR INTERNATIONAL POLICY FRAMEWORKS ON DISASTERS

{p((490, 492), (495, 500))}

{p((501, 519))}

{p((520, 525))}

{p((526, 538))}
"""
    with open(path, "w", encoding="utf-8") as f:
        f.write(out)
    print(f"Cleaned Chapter 17 -> {path} ({len(out)} chars)")


if __name__ == "__main__":
    clean_ch16()
    clean_ch17()
