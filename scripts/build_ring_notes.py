#!/usr/bin/env python3
"""Generate A4 10-up (2x5) double-sided ultra-concise, large-font study ring-note PDFs.

Each 105x59.4mm card shows only what matters for fast memorization at readable size:
1. Title + 3 review checkboxes
2. Primary mnemonic (두음) in a highlighted box
3. Short one-sentence core definition
4. Key exam keywords as clean pills/tags
"""

import argparse
import html
import json
import re
from pathlib import Path

WORKSPACE_ROOT = Path(__file__).resolve().parent.parent
DATA_JSON = WORKSPACE_ROOT / "static" / "flashcards" / "data.json"
SPLITS_JSON = WORKSPACE_ROOT / "scripts" / "ring_note_splits.json"
PRIORITIES_JSON = WORKSPACE_ROOT / "scripts" / "ring_note_priorities.json"
OUT_DIR = WORKSPACE_ROOT / "static" / "resources" / "ring-notes"
TMP_HTML_DIR = Path("/tmp/itpe-ring-notes-html")

TITLE_OVERRIDES: dict[str, str] = {
    "01_InfoStrategy_ar-ma-time-series": "자기회귀(AR) · 이동평균(MA)",
    "01_InfoStrategy_coso-iso31000-risk-governance": "내부통제 COSO · ISO 31000",
    "01_InfoStrategy_it-audit-operation-maintenance": "IT 감리 (운영 · 유지보수)",
    "01_InfoStrategy_itsm-itil-service-management__3": "ITIL 인시던트·문제·포트폴리오",
    "01_InfoStrategy_outsourcing-sla-ola": "IT 아웃소싱 · SLA/OLA 관리",
    "01_InfoStrategy_project-program-portfolio-pmbok__1": "IT 프로젝트 관리 (PMBOK)",
    "01_InfoStrategy_project-program-portfolio-pmbok__2": "프로젝트·프로그램·포트폴리오",
    "01_InfoStrategy_project-risk-management": "프로젝트 위험관리 (PMBOK)",
    "01_InfoStrategy_reshoring-ict": "리쇼어링·제조 혁신 ICT",
    "01_InfoStrategy_rfp-proposal": "제안요청서(RFP) 목차·요구사항",
    "01_InfoStrategy_stakeholder-management-salience-model": "이해관계자 관리 · Salience 모델",
    "01_InfoStrategy_scm-white-label": "SCM·화이트 레이블 마케팅",
    "01_InfoStrategy_startup-data-analysis": "스타트업 분석 (Funnel·Cohort·VDT)",
    "01_InfoStrategy_strategy-analysis-frameworks__1": "경영환경 분석 (SWOT·STP·3C·PEST)",
    "01_InfoStrategy_task-change-management": "공공SW 과업변경 기준·절차",
    "02_SoftwareEngineering_ai-generated-code-license-risk": "AI 생성 코드·오픈소스 라이선스",
    "02_SoftwareEngineering_information-hiding": "SW 설계 원리 (추상화·정보은닉·모듈화)",
    "02_SoftwareEngineering_iso-25010": "ISO/IEC 25010:2023 품질모델",
    "02_SoftwareEngineering_opensource-license-sbom": "오픈소스 라이선스 · SBOM 관리",
    "02_SoftwareEngineering_performance-testing-littlelaw": "성능 테스트 · 리틀의 법칙",
    "02_SoftwareEngineering_qa-qc-7tools": "QA·QC와 품질관리 7도구",
    "02_SoftwareEngineering_solid-principles": "SOLID·다형성·의존성 주입",
    "02_SoftwareEngineering_super-app-mini-app": "슈퍼앱과 미니앱 아키텍처",
    "02_SoftwareEngineering_sw-architecture-styles__1": "SW 아키텍처 스타일·ATAM",
    "02_SoftwareEngineering_sw-cost-estimation": "기능점수(FP)·SW 비용산정",
    "02_SoftwareEngineering_sw-maintenance-3r__1": "Lehman 진화 법칙 · ISO 14764",
    "02_SoftwareEngineering_sw-maintenance-3r__2": "SW 유지보수 3R (역·재·재)",
    "02_SoftwareEngineering_sw-procurement-process": "SW 단계별 발주·직접구매",
    "02_SoftwareEngineering_sw-quality-performance-test": "SW 품질성능 시험·GS인증",
    "02_SoftwareEngineering_sw-testing-fundamentals__1": "테스트 7원칙·테스트 용이성",
    "02_SoftwareEngineering_uml-design-pattern__2": "GoF 패턴 (생성·구조·행위)",
    "03_DataProcessing_basic-data-structures": "연결 리스트·이진 탐색 트리",
    "03_DataProcessing_bigdata-platform-lambda-kappa-kafka": "빅데이터 플랫폼 (람다·카파·카프카)",
    "03_DataProcessing_crisp-dm-semma": "데이터마이닝 (CRISP-DM·SEMMA)",
    "03_DataProcessing_crud-matrix-data-modeling": "데이터 모델링·CRUD 매트릭스",
    "03_DataProcessing_data-analysis-flow-eda": "데이터 분석 Flow (EDA·모델링)",
    "03_DataProcessing_data-analysis-governance-maturity": "분석 거버넌스·CoA·성숙도",
    "03_DataProcessing_dataops-vs-devops": "DataOps와 DevOps 비교",
    "03_DataProcessing_db-ansi-sparc-architecture": "ANSI/SPARC DB 3단계 구조",
    "03_DataProcessing_db-cap-pacelc": "분산 DB CAP · PACELC 이론",
    "03_DataProcessing_db-index-structures": "DB 인덱스 (클러스터드·논클러스터드)",
    "03_DataProcessing_decision-tree-gini-entropy": "의사결정나무·지니·엔트로피",
    "03_DataProcessing_dw-ldw-dimensional-modeling": "LDW·DW 다차원 (Star/Snowflake)",
    "03_DataProcessing_kfold-cross-validation": "k-fold 교차검증·모델 평가",
    "03_DataProcessing_nosql-types-modeling__1": "NoSQL 4대 유형 · Query-Driven",
    "03_DataProcessing_recommender-system-cf-mf": "추천 시스템 (CBF·CF·행렬분해)",
    "03_DataProcessing_sna-social-network-analysis": "소셜 네트워크 분석 (SNA·중심성)",
    "03_DataProcessing_spatial-database-gis": "공간 DB · 연산자 · R-Tree",
    "03_DataProcessing_text-mining-opinion-mining": "텍스트 마이닝 · 오피니언 마이닝",
    "03_DataProcessing_vector-database-hnsw-ivf": "벡터 DB · HNSW/IVF 검색",
    "04_ComputerSystems_ai-datacenter-infra": "AI 데이터센터 인프라 구축",
    "04_ComputerSystems_algorithm-design-paradigms": "알고리즘 설계기법 · 그래프 순회",
    "04_ComputerSystems_blockchain-network-types": "블록체인 유형 (퍼블릭·프라이빗)",
    "04_ComputerSystems_chiplet-advanced-packaging": "칩렛 · 어드밴스드 패키징",
    "04_ComputerSystems_computer-architecture-von-neumann-harvard": "폰노이만·하버드 구조",
    "04_ComputerSystems_dr-strategy-availability": "DR 전략 · RTO/RPO · Five Nines",
    "04_ComputerSystems_hbm-cxl-pim": "차세대 메모리 (HBM·CXL·PIM)",
    "04_ComputerSystems_memory-areas-dynamic-allocation": "프로세스 메모리·동적 할당",
    "04_ComputerSystems_os-synchronization__1": "프로세스 동기화 · 임계영역",
    "04_ComputerSystems_parallel-computing-npu__1": "병렬 컴퓨팅 · Flynn 분류",
    "04_ComputerSystems_segmentation-fault-memory-protection": "세그멘테이션 오류·메모리 보호",
    "04_ComputerSystems_server-network-redundancy": "서버·네트워크 이중화 (L4/공공망)",
    "04_ComputerSystems_shortest-path-mst": "최단경로·최소신장트리(MST)",
    "04_ComputerSystems_sorting-algorithms": "선택·삽입·퀵정렬",
    "05_Networks_subnetting-vlsm__2": "VLSM · CIDR 주소 체계",
    "06_InfoSecurity_access-control-secure-os__1": "접근통제 (MAC·DAC·RBAC·ABAC)",
    "06_InfoSecurity_access-control-secure-os__2": "Secure OS · Bell-LaPadula",
    "06_InfoSecurity_ai-frontier-model-security-threat": "프론티어 AI 모델 보안 위협",
    "06_InfoSecurity_ai-privacy-biometric-threats": "AI 프라이버시 · 안면인식 · 딥페이크",
    "06_InfoSecurity_apec-cbpr-cross-border-privacy": "APEC CBPR·국경 간 개인정보",
    "06_InfoSecurity_asn1-ber-der-encoding": "ASN.1 인코딩 · BER/DER/CER",
    "06_InfoSecurity_ciphertext-attack-hash-function": "암호문 공격 4유형 · Rainbow Table",
    "06_InfoSecurity_ciphertext-attack-hash-function__2": "해시 취약점·레인보우 테이블 방어",
    "06_InfoSecurity_covert-social-engineering-attacks__1": "워터링홀 · 스피어피싱 공격",
    "06_InfoSecurity_covert-social-engineering-attacks__3": "다크웹 (Dark Web) · Tor",
    "06_InfoSecurity_digital-forensics-artifact": "디지털 포렌식 아티팩트 (Windows)",
    "06_InfoSecurity_drm-dlp-content-protection": "DRM(저작권) · DLP(유출방지)",
    "06_InfoSecurity_fido-passwordless": "FIDO 2.0·패스워드리스",
    "06_InfoSecurity_hash-collision-resolution": "해시함수 · 충돌·오버플로우 해결",
    "06_InfoSecurity_information-security-cia-goals": "정보보안 3대 목적 (CIA 트라이어드)",
    "06_InfoSecurity_model-inversion-membership-inference": "AI 모델 전도 · 멤버십 추론 공격",
    "06_InfoSecurity_ot-ics-security-purdue-62443": "OT/ICS 보안 (Purdue·62443)",
    "06_InfoSecurity_owasp-llm-top10-prompt-injection": "OWASP LLM·프롬프트 인젝션",
    "06_InfoSecurity_owasp-top10-security": "OWASP Top 10:2025 웹 취약점",
    "06_InfoSecurity_privacy-governance-pbd-pia-iso__2": "ISO 29100 · 27701 (개인정보)",
    "06_InfoSecurity_pseudonymization-data-safe-zone": "가명처리 · 데이터안심구역",
    "06_InfoSecurity_sandbox-and-whitebox": "샌드박스와 화이트박스",
    "06_InfoSecurity_supply-chain-cloud-native-security__2": "클라우드 네이티브 보안 (4C·CNAPP)",
    "06_InfoSecurity_transport-layer-security-ssl-ipsec-vpn": "전송계층 보안 (SSL/TLS·IPSec·VPN)",
    "06_InfoSecurity_ttps-attack-surface-lateral-movement__1": "TTPs · MITRE ATT&CK",
    "06_InfoSecurity_wifi-security-network-devices": "네트워크 보안장비 · 무선랜 보안",
    "06_InfoSecurity_wifi-security-network-devices__1": "네트워크 장비·FW/IDS/IPS/VPN",
    "07_SystemEvaluation_hw-sizing-benchmark": "HW 벤치마크 테스트 (BMT·PoC)",
    "07_SystemEvaluation_iops-throughput": "IOPS와 Throughput 성능지표",
    "08_EmergingTech_ai-basic-law-user-protection": "인공지능기본법 · 이용자 보호",
    "08_EmergingTech_ai-datacenter-special-act": "AI 데이터센터 산업 진흥 특별법",
    "08_EmergingTech_ai-hardware-gpu-tpu-multigpu": "AI 학습 하드웨어 (GPU·TPU·분산)",
    "08_EmergingTech_ip-rights-sw-impact-assessment": "지식재산권·SW 영향평가",
    "08_EmergingTech_ai-risk-governance-standards__1": "NIST AI RMF (위험관리)",
    "08_EmergingTech_ai-risk-governance-standards__2": "ISO/IEC 42001 (AIMS)",
    "08_EmergingTech_ai-risk-governance-standards__3": "AI 윤리원칙 (2020·2026) · 신뢰성",
    "08_EmergingTech_ai-risk-governance-standards__4": "AI 거버넌스 규제 · EU GPAI",
    "08_EmergingTech_ai-transformation-digital-textbook": "AI 전환(AX) · AI 디지털교과서",
    "08_EmergingTech_aiaas-public-saas-guideline": "AIaaS · 공공부문 SaaS 가이드",
    "08_EmergingTech_autonomous-driving-navigation-safety__1": "자율주행 ADAS/ADS (SAE J3016)",
    "08_EmergingTech_autonomous-driving-navigation-safety__2": "자율주행 안전표준 (SOTIF·ISO 8800)",
    "08_EmergingTech_autonomous-driving-navigation-safety__3": "IMO 자율운항선박(MASS)·보안",
    "08_EmergingTech_cloud-service-model-multicloud": "클라우드 유형 · 멀티클라우드",
    "08_EmergingTech_hyperparameter-tuning-bayesian-optimization": "하이퍼파라미터 · 베이지안 최적화",
    "08_EmergingTech_intelligent-edge-ondevice-ai": "지능형 엣지 · 온디바이스 AI",
    "08_EmergingTech_large-scale-ai-public-sector": "초거대 AI · 공공부문 LLM 가이드",
    "08_EmergingTech_large-sw-proposal-evaluation": "조달청 제안서평가 · 대형SW 전문평가",
    "08_EmergingTech_llm-lightweight-inference-performance__1": "LLM 압축 · PEFT · KV 캐시",
    "08_EmergingTech_llm-lightweight-inference-performance__3": "Paged Attention (vLLM KV 캐시)",
    "08_EmergingTech_mcts-ai-fundamental-limits": "MCTS · 차원의 저주 · 모라벡 역설",
    "08_EmergingTech_multimodal-llm-generative-model-quality__3": "생성형 AI 학습데이터 품질검증",
    "08_EmergingTech_national-ai-computing-center": "국가AI컴퓨팅센터 구축·운영",
    "08_EmergingTech_physical-ai-vla": "피지컬 AI와 VLA 모델",
    "08_EmergingTech_public-cloud-procurement-safety-review": "공공 클라우드 조달 · CSAP 검토",
    "08_EmergingTech_rpa-hyperautomation": "RPA와 하이퍼오토메이션",
    "08_EmergingTech_smart-city-data-sustainability": "스마트시티 데이터·지속가능성",
    "08_EmergingTech_vpp-ai-optimization-rl-gnn-timeseries": "VPP향 AI 최적화 (RL·GNN·시계열)",
}

MNEMONIC_OVERRIDES: dict[str, str] = {
    "02_SoftwareEngineering_agile-estimation": "**INVEST** (독립·협상 가능·가치·추정 가능·작은 크기·테스트 가능)",
    "04_ComputerSystems_cpu-registers-status-flags": "**PC·IR·MAR·MBR·AC** (다음 명령 주소·현재 명령·메모리 주소·전송 데이터·누산값)",
    "05_Networks_multimedia-streaming-protocols": "**RTMP·HLS·DASH·RTSP·WebRTC·SRT** (인제스트·분할 전송·적응형 전송·재생 제어·실시간 통신·저지연 전송)",
    "06_InfoSecurity_api-aiot-security": "**BOLA·BFLA·BOPLA·SSRF** (객체 인가·기능 인가·객체 속성 인가·서버 측 요청 위조)",
    "06_InfoSecurity_fds-fraud-detection-system": "**정·분·거·대·모** (정보 수집·분석 엔진·거래 점수·대응 모듈·모니터링)",
    "06_InfoSecurity_owasp-llm-top10-prompt-injection": "**출·권·검** (프롬프트 인젝션 대응: 입력 출처 구분·도구 최소 권한·출력 검증)",
}


def compact_title(card_id: str, title: str) -> str:
    """Shorten overly long card titles so distinguishing words are never lost to ellipsis."""
    if card_id in TITLE_OVERRIDES:
        return TITLE_OVERRIDES[card_id]
    s = title.strip()
    if len(s) <= 23:
        return s
    s = re.sub(r"\(([A-Za-z0-9\-/· ]{2,14}),\s*[A-Za-z]+\s+[^)]{4,}\)", r"(\1)", s)
    if re.search(r"[가-힣]", re.sub(r"\([^)]*\)", "", s)):
        s = re.sub(r"\s*\([A-Za-z][A-Za-z0-9\s\-/&,.]{9,}\)", "", s)
    s = re.sub(r":\s*필요성,\s*기법,\s*발전\s*방안$", "", s)
    s = re.sub(r"\s*총론과\s*수행\s*단계$", "", s)
    s = re.sub(r"의\s*개념과\s*원칙,\s*적용\s*프로세스$", "", s)
    s = re.sub(r"\s*\((?:[^)]{22,})\)$", "", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def clean_latex_math(text: str) -> str:
    """Convert common inline LaTeX math snippets to clean Unicode for print."""
    def _rep(m: re.Match) -> str:
        s = m.group(1)
        replacements = [
            (r"\\times", "×"),
            (r"\\cdot", "·"),
            (r"\\lambda", "λ"),
            (r"\\rightarrow", "→"),
            (r"\\infty", "∞"),
            (r"\\le", "≤"),
            (r"\\ge", "≥"),
            (r"\\neq", "≠"),
            (r"\\approx", "≈"),
            (r"\\mu", "μ"),
            (r"\\sigma", "σ"),
            (r"\\theta", "θ"),
            (r"\\alpha", "α"),
            (r"\\beta", "β"),
            (r"\\Delta", "Δ"),
            (r"\\sum", "Σ"),
            (r"\\frac\{([^}]+)\}\{([^}]+)\}", r"(\1)/(\2)"),
        ]
        for pat, dst in replacements:
            s = re.sub(pat, dst, s)
        return s.replace("{", "").replace("}", "").strip()

    return re.sub(r"\$([^$]+)\$", _rep, text)


def md_inline_to_html(text: str) -> str:
    text = clean_latex_math(text)
    text = text.replace("<br>", " ").replace("&nbsp;", " ")
    text = re.sub(r"\s+", " ", text).strip()
    text = text.replace("`", "")
    text = html.escape(text)
    text = re.sub(r"\*\*((?:(?!\*\*).)+)\*\*", r"<strong>\1</strong>", text)
    return text


def clean_plain(text: str) -> str:
    text = clean_latex_math(text)
    text = text.replace("<br>", " ").replace("&nbsp;", " ")
    text = re.sub(r"\*\*([^*]+)\*\*", r"\1", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def auto_bold_keywords(def_text: str, kw_text: str, max_bold: int = 4) -> str:
    """If definition lacks **bold** markers, highlight up to max_bold exam keywords found in it."""
    if "**" in def_text or not kw_text:
        return def_text
    plain_kw = clean_plain(kw_text)
    raw_parts = re.split(r"[,/]", plain_kw)
    candidates: list[str] = []
    for p in raw_parts:
        p = p.strip()
        if not p:
            continue
        # Extract both outer phrase and inner parenthetical term if meaningful
        base = re.sub(r"\s*\([^)]*\)", "", p).strip()
        if len(base) >= 2:
            candidates.append(base)
        for inner in re.findall(r"\(([^)]+)\)", p):
            inner = inner.strip()
            if 2 <= len(inner) <= 18 and not re.search(r"[·→]", inner):
                candidates.append(inner)
    # Deduplicate and sort longest-first so longer terms match before substrings
    seen: set[str] = set()
    ordered: list[str] = []
    for c in sorted(candidates, key=len, reverse=True):
        if c not in seen:
            seen.add(c)
            ordered.append(c)

    result = def_text
    count = 0
    for term in ordered:
        if count >= max_bold:
            break
        # Avoid matching inside already bolded spans
        parts = re.split(r"(\*\*[^*]+\*\*)", result)
        matched = False
        for i in range(0, len(parts), 2):
            if term in parts[i]:
                parts[i] = parts[i].replace(term, f"**{term}**", 1)
                matched = True
                break
        if matched:
            result = "".join(parts)
            count += 1
    return result


def short_definition(text: str, kw_text: str = "", max_len: int = 185) -> str:
    first_seg = clean_latex_math(text.split("<br>")[0].strip())
    first_seg = auto_bold_keywords(first_seg, kw_text)
    if len(clean_plain(first_seg)) <= max_len:
        return md_inline_to_html(first_seg)
    for sep in (". ", "다. ", "다.", "며, ", "으로, "):
        idx = first_seg.find(sep)
        if 28 <= idx <= max_len:
            cut = first_seg[: idx + (1 if sep.startswith("다") else 0)].rstrip(", ")
            return md_inline_to_html(cut)
    cut = first_seg[:max_len]
    if cut.count("**") % 2 == 1:
        cut = cut[: cut.rfind("**")]
    cut = cut.rsplit(" ", 1)[0].rstrip(",·: ")
    return md_inline_to_html(cut)


def compact_mnemonic(item: str) -> str:
    """Keep full initial decoding readable in 1-2 slim lines without '...' truncation."""
    s = re.sub(r"^-\s*", "", item.strip()).rstrip("| ").strip()
    s = s.replace("➔", "→")
    # Strip trailing commentary after em-dash when long
    if len(clean_plain(s)) > 62 and " — " in s:
        s = s.split(" — ", 1)[0].strip()
        if s.count("(") > s.count(")"):
            s += ")"
    # Compact redundant English words right after Korean terms when still long
    if len(clean_plain(s)) > 68:
        s = re.sub(r"([가-힣])\s+[A-Za-z][A-Za-z0-9&/\- ]{2,22}(?=[,·)→])", r"\1", s)
        s = re.sub(r"\s*\([^()]{1,20}\)", lambda m: m.group(0) if ":" in m.group(0) else "", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def parse_mnemonics(mnemonics: list[str], max_items: int = 1) -> list[str]:
    if not mnemonics:
        return []
    out: list[str] = []
    for item in mnemonics[:max_items]:
        cleaned = compact_mnemonic(item)
        if cleaned:
            out.append(md_inline_to_html(cleaned))
    return out


def parse_keyword_pills(kw_text: str, max_pills: int = 5) -> list[str]:
    plain = clean_plain(kw_text)
    if not plain:
        return []
    # Split on commas outside parentheses
    parts = [p.strip() for p in re.split(r",\s*(?![^()]*\))", plain) if p.strip()]
    pills = []
    for p in parts[:max_pills]:
        # Keep each pill concise (strip long parenthetical explanations if > 22 chars)
        if len(p) > 22:
            p = re.sub(r"\s*\([^)]*\)", "", p).strip()
        if p:
            pills.append(html.escape(p))
    return pills


def render_study_card(card: dict, card_num: str = "", priority: str = "") -> str:
    if card.get("is_empty"):
        return """
        <div class="card card-empty">
          <div class="punch-hole"></div>
          <div class="card-header">
            <span class="card-title-empty">메모 · ①이해 ②두음현출 ③백지재현 · A필수 B중요 C직전</span>
            <div class="checks"><span class="check-box">1</span><span class="check-box">2</span><span class="check-box">3</span></div>
          </div>
          <div class="empty-grid"></div>
        </div>"""

    raw_title = card.get("doc_title") or card.get("title", "")
    card_id = card.get("ring_id", "")
    title = html.escape(compact_title(card_id, raw_title))
    kw_raw = card.get("keywords", "")
    def_html = short_definition(card.get("definition", ""), kw_text=kw_raw, max_len=185)
    pills = parse_keyword_pills(kw_raw, max_pills=5)
    mnemonic = MNEMONIC_OVERRIDES.get(card_id)
    mnemonic_items = parse_mnemonics([mnemonic] if mnemonic else card.get("mnemonics") or [], max_items=1)

    num_badge = f'<span class="card-num">{card_num}</span>' if card_num else ""
    tier_badge = (
        f'<span class="tier-badge tier-{priority.lower()}">{priority}</span>'
        if priority in ("A", "B", "C")
        else ""
    )
    pills_html = "".join(f'<span class="kw-pill">{p}</span>' for p in pills)
    kw_block = f'<div class="kw-wrap">{pills_html}</div>' if pills_html else ""
    if mnemonic_items:
        m_rows = "".join(f'<div class="m-row">{m}</div>' for m in mnemonic_items)
        mnemonic_block = f'<div class="mnemonic-box">{m_rows}</div>'
    else:
        mnemonic_block = ""

    return f"""
    <div class="card">
      <div class="punch-hole"></div>
      <div class="card-header">
        {num_badge}
        {tier_badge}
        <span class="card-title">{title}</span>
        <div class="checks">
          <span class="check-box">1</span>
          <span class="check-box">2</span>
          <span class="check-box">3</span>
        </div>
      </div>
      <div class="study-body">
        <div class="def-box">{def_html}</div>
        {kw_block}
        {mnemonic_block}
      </div>
    </div>"""


HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8" />
  <title>{doc_title}</title>
  <style>
    @page {{
      size: A4 portrait;
      margin: 0;
    }}
    * {{
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }}
    html, body {{
      width: 210mm;
      background: #ffffff;
      color: #0f172a;
      font-family: "Apple SD Gothic Neo", "Pretendard", "Noto Sans KR", -apple-system, sans-serif;
      word-break: keep-all;
      -webkit-print-color-adjust: exact;
      print-color-adjust: exact;
    }}
    .page {{
      width: 210mm;
      height: 297mm;
      display: grid;
      grid-template-columns: repeat(2, 105mm);
      grid-template-rows: repeat(5, 59.4mm);
      page-break-after: always;
      break-after: page;
      position: relative;
      overflow: hidden;
    }}
    .page:last-child {{
      page-break-after: auto;
      break-after: auto;
    }}
    .card {{
      width: 105mm;
      height: 59.4mm;
      position: relative;
      overflow: hidden;
    }}
    .card:nth-child(odd) {{
      border-right: 0.25mm dashed #94a3b8;
    }}
    .card:nth-child(-n+8) {{
      border-bottom: 0.25mm dashed #94a3b8;
    }}

    /* 링 펀칭 구멍 가이드 마크 */
    .punch-hole {{
      position: absolute;
      top: 9.2mm;
      width: 5.5mm;
      height: 5.5mm;
      border: 0.25mm dashed #94a3b8;
      border-radius: 50%;
      pointer-events: none;
    }}
    .punch-hole::before, .punch-hole::after {{
      content: "";
      position: absolute;
      background: #94a3b8;
    }}
    .punch-hole::before {{
      width: 3mm; height: 0.2mm; top: 50%; left: 50%; transform: translate(-50%, -50%);
    }}
    .punch-hole::after {{
      width: 0.2mm; height: 3mm; top: 50%; left: 50%; transform: translate(-50%, -50%);
    }}
    .page-front .punch-hole {{
      left: 9.5mm;
      transform: translate(-50%, -50%);
    }}
    .page-back .punch-hole {{
      right: 9.5mm;
      transform: translate(50%, -50%);
    }}

    /* 상단 헤더 */
    .card-header {{
      position: absolute;
      top: 4.8mm;
      height: 8.2mm;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 1.4mm;
      border-bottom: 0.4mm solid #94a3b8;
      padding-bottom: 0.7mm;
    }}
    .page-front .card-header {{
      left: 14.2mm;
      right: 5.5mm;
    }}
    .page-back .card-header {{
      left: 5.5mm;
      right: 14.2mm;
    }}
    .card-num {{
      font-size: 7.4pt;
      font-weight: 800;
      color: #ffffff;
      background: #334155;
      padding: 0.35mm 1.25mm;
      border-radius: 0.7mm;
      flex-shrink: 0;
      letter-spacing: 0.01em;
    }}
    .tier-badge {{
      font-size: 7.2pt;
      font-weight: 800;
      padding: 0.3mm 1.15mm;
      border-radius: 0.7mm;
      flex-shrink: 0;
      line-height: 1.1;
    }}
    .tier-a {{
      color: #be123c;
      background: #ffe4e6;
      border: 0.2mm solid #fda4af;
    }}
    .tier-b {{
      color: #1d4ed8;
      background: #dbeafe;
      border: 0.2mm solid #93c5fd;
    }}
    .tier-c {{
      color: #475569;
      background: #f1f5f9;
      border: 0.2mm solid #cbd5e1;
    }}
    .card-title {{
      font-size: 10.4pt;
      font-weight: 800;
      color: #0f172a;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
      flex: 1;
      min-width: 0;
    }}
    .card-title-empty {{
      font-size: 6.8pt;
      font-weight: 700;
      color: #64748b;
    }}
    .checks {{
      display: flex;
      align-items: center;
      gap: 0.9mm;
      flex-shrink: 0;
    }}
    .check-box {{
      display: inline-flex;
      align-items: center;
      justify-content: center;
      width: 2.8mm;
      height: 2.8mm;
      border: 0.25mm solid #94a3b8;
      border-radius: 0.4mm;
      font-size: 5.2pt;
      font-weight: 700;
      color: #94a3b8;
      line-height: 1;
    }}

    /* 본문: 토픽명·정의가 주인공(70%+), 키워드·두음은 맨 아래 슬림 보조 */
    .study-body {{
      position: absolute;
      top: 13.8mm;
      left: 5.5mm;
      right: 5.5mm;
      bottom: 4.3mm;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      gap: 1.1mm;
      overflow: hidden;
    }}
    .def-box {{
      font-size: 9.8pt;
      font-weight: 500;
      line-height: 1.38;
      color: #0f172a;
      padding: 0.2mm 0.3mm 0 0.3mm;
      flex: 1;
      overflow: hidden;
    }}
    .def-box strong {{
      font-weight: 800;
      color: #1e3a8a;
      background: #eff6ff;
      padding: 0 0.35mm;
      border-radius: 0.4mm;
    }}
    .kw-wrap {{
      display: flex;
      flex-wrap: wrap;
      gap: 0.75mm;
      flex-shrink: 0;
    }}
    .kw-pill {{
      font-size: 7.1pt;
      font-weight: 700;
      color: #334155;
      background: #f1f5f9;
      padding: 0.25mm 1.25mm;
      border-radius: 0.7mm;
      white-space: nowrap;
    }}
    .mnemonic-box {{
      font-size: 7.6pt;
      line-height: 1.25;
      color: #334155;
      background: #fefce8;
      border-left: 0.7mm solid #eab308;
      padding: 0.45mm 1.25mm;
      border-radius: 0.4mm;
      flex-shrink: 0;
    }}
    .mnemonic-box strong {{
      color: #854d0e;
      font-weight: 800;
    }}
    .m-row {{
      overflow: hidden;
      display: -webkit-box;
      -webkit-line-clamp: 2;
      -webkit-box-orient: vertical;
    }}
    .m-row::before {{
      content: "🧠 ";
      font-size: 7.0pt;
    }}

    /* 빈 여분 카드 */
    .empty-grid {{
      position: absolute;
      top: 14.8mm; left: 6mm; right: 6mm; bottom: 5.5mm;
      background-image:
        linear-gradient(to right, #e2e8f0 0.2mm, transparent 0.2mm),
        linear-gradient(to bottom, #e2e8f0 0.2mm, transparent 0.2mm);
      background-size: 5mm 5mm;
    }}
  </style>
</head>
<body>
{pages_html}
</body>
</html>
"""


def write_deck_html(numbered: list[tuple[dict, str, str]], out_path: Path, doc_title: str) -> int:
    """Pad deck to a multiple of 20 (full double-sided sheets) and write HTML."""
    padded = list(numbered)
    rem = len(padded) % 20
    if rem:
        padded.extend([({"is_empty": True}, "", "") for _ in range(20 - rem)])
    pages: list[str] = []
    for page_idx, i in enumerate(range(0, len(padded), 10)):
        chunk = padded[i : i + 10]
        cls = "page-front" if (page_idx % 2 == 0) else "page-back"
        cards_html = "".join(render_study_card(c, num, prio) for c, num, prio in chunk)
        pages.append(f'<div class="page {cls}">{cards_html}</div>')
    out_path.write_text(
        HTML_TEMPLATE.format(doc_title=doc_title, pages_html="\n".join(pages)),
        encoding="utf-8",
    )
    return len(pages)


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate A4 10-up double-sided study ring-note HTMLs.")
    parser.add_argument(
        "--tier",
        choices=["all", "a", "ab"],
        default="all",
        help="Filter cards by priority tier: all (default, also builds 00_Essential_TierA), a, or ab",
    )
    args = parser.parse_args()
    allowed_tiers = {"all": {"A", "B", "C"}, "a": {"A"}, "ab": {"A", "B"}}[args.tier]

    data = json.loads(DATA_JSON.read_text(encoding="utf-8"))
    splits = json.loads(SPLITS_JSON.read_text(encoding="utf-8")) if SPLITS_JSON.exists() else {}
    priorities = (
        json.loads(PRIORITIES_JSON.read_text(encoding="utf-8"))
        if PRIORITIES_JSON.exists()
        else {}
    )
    categories = data["categories"]
    cards_by_cat: dict[str, list[dict]] = {cid: [] for cid in categories}
    split_count = 0
    for card in data["cards"]:
        cid = card.get("category_id")
        if cid not in cards_by_cat:
            continue
        card_id = card.get("id", "")
        if card_id in splits:
            split_count += 1
            for s_idx, sub in enumerate(splits[card_id], start=1):
                cards_by_cat[cid].append({
                    "ring_id": f"{card_id}__{s_idx}",
                    "category_id": cid,
                    "doc_title": sub["title"],
                    "title": sub["title"],
                    "definition": sub["definition"],
                    "keywords": sub.get("keywords", ""),
                    "mnemonics": sub.get("mnemonics", []),
                })
        else:
            c_copy = dict(card)
            c_copy["ring_id"] = card_id
            cards_by_cat[cid].append(c_copy)
    print(f"Applied {split_count} bundled-topic splits from {SPLITS_JSON.name} (mode={args.tier.upper()})")

    TMP_HTML_DIR.mkdir(parents=True, exist_ok=True)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    # Clean stale HTMLs in temp dir before writing
    for old in TMP_HTML_DIR.glob("*.html"):
        old.unlink()

    total = 0
    tier_counts = {"A": 0, "B": 0, "C": 0}
    essential_a_deck: list[tuple[dict, str, str]] = []

    for cid in sorted(cards_by_cat.keys()):
        cards = list(cards_by_cat[cid])
        cat_prefix = cid.split("_")[0]
        full_numbered = [
            (c, f"{cat_prefix}-{idx:02d}", priorities.get(c.get("ring_id", ""), "B"))
            for idx, c in enumerate(cards, start=1)
        ]
        for _, _, prio in full_numbered:
            if prio in tier_counts:
                tier_counts[prio] += 1
        essential_a_deck.extend(item for item in full_numbered if item[2] == "A")

        filtered = [item for item in full_numbered if item[2] in allowed_tiers]
        if not filtered:
            continue
        total += len(filtered)
        suffix = "" if args.tier == "all" else f"_{args.tier.upper()}"
        html_path = TMP_HTML_DIR / f"{cid}{suffix}.html"
        doc_title = categories[cid].get("name", cid)
        page_count = write_deck_html(filtered, html_path, doc_title)
        print(f"HTML ready: {cid}{suffix} ({len(filtered)} cards, {page_count} pages / {page_count//2} sheets)")

    if args.tier == "all" and essential_a_deck:
        a_path = TMP_HTML_DIR / "00_Essential_TierA.html"
        a_pages = write_deck_html(essential_a_deck, a_path, "필수 암기 링노트 (A등급)")
        print(f"HTML ready: 00_Essential_TierA ({len(essential_a_deck)} A-tier cards, {a_pages} pages / {a_pages//2} sheets)")

    print(f"Total rendered cards: {total} | Tier totals: {tier_counts}")


if __name__ == "__main__":
    main()
