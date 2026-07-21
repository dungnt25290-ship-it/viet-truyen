#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
VIẾT TRUYỆN — engine sinh THÂN truyện drama gia đình dài (chỉ 1 file, không phụ thuộc gì ngoài Python).

  python3 viet_truyen.py "Con dâu vu oan mẹ chồng ăn cắp để chiếm nhà"   # tự nhập cốt
  python3 viet_truyen.py                                                  # DeepSeek tự bịa cốt
  python3 viet_truyen.py --hoi 12 "cốt truyện..."                         # 12 hơi (dài hơn)
  python3 viet_truyen.py --hoi 9                                          # 9 hơi (mặc định), cốt tự bịa

Ra file THÂN TRUYỆN thuần (không lời chào kênh, không cảm ơn) tại: truyen/<slug>.md

Cần: file .env cùng thư mục có DEEPSEEK_API_KEY=sk-... (tự mua key, xem .env.example).
Lõi gọi API bằng urllib chuẩn — KHÔNG cần pip install gì.

Sau mỗi 20 truyện, engine tự gọi hoc_dna.py để MỞ RỘNG DNA (đọc lại truyện + search mạng nếu có Tavily).
"""
import os, sys, re, json, time, unicodedata, urllib.request, urllib.error, subprocess

APP = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(APP, "truyen")
STYLE_PATH = os.path.join(APP, "style-drama.md")
ENV_PATH = os.path.join(APP, ".env")

API_BASE = "https://api.deepseek.com"
MODEL = "deepseek-chat"          # writer — GIỐNG HỆT bản gốc (alias deepseek-v4-flash, mode KHÔNG nghĩ)
MODEL_FLASH = "deepseek-chat"    # outline/title — cũng flash không nghĩ
N_HOI_DEFAULT = 9                # ~9 hơi × ~9k = ~80k ký tự; kéo lên tùy ý bằng --hoi
HOC_DNA_MOI = 20                 # cứ 20 truyện tự mở rộng DNA 1 lần


# ═══════════════ .env + API KEY ═══════════════
def _env(name):
    v = os.environ.get(name)
    if v:
        return v.strip()
    if os.path.exists(ENV_PATH):
        for line in open(ENV_PATH, encoding="utf-8"):
            line = line.strip()
            if line.startswith(name + "="):
                return line.split("=", 1)[1].strip().strip('"').strip("'")
    return ""


def _key():
    k = _env("DEEPSEEK_API_KEY")
    if not k:
        raise RuntimeError(
            "Thiếu DEEPSEEK_API_KEY. Tạo file .env cùng thư mục với dòng: DEEPSEEK_API_KEY=sk-...\n"
            "(Tự mua key tại https://platform.deepseek.com — xem .env.example.)")
    return k


# ═══════════════ GỌI DEEPSEEK (urllib thuần, giữ y bản gốc) ═══════════════
def _resolve_model(model):
    """'deepseek-chat'/'deepseek-reasoner' là ALIAS của 'deepseek-v4-flash' (mode không-nghĩ/có-nghĩ).
    ⚠️ BẪY THẬT: gọi 'deepseek-v4-flash' TRẦN nó MẶC ĐỊNH BẬT thinking -> content RỖNG khi max_tokens
    nhỏ + đốt token. PHẢI ép {"thinking":{"type":"disabled"}} cho mode thường. GIỮ NGUYÊN từ gốc."""
    if model in ("deepseek-v4-flash-thinking", "deepseek-reasoner"):
        return "deepseek-v4-flash", True
    if model in ("deepseek-v4-flash", "deepseek-chat"):
        return "deepseek-v4-flash", False
    return model, None


def chat(messages, model=MODEL, max_tokens=9000, temperature=1.0, retries=4, timeout=600, extra=None):
    """Gọi /chat/completions, trả dict {content, finish_reason, usage}. Retry 4 lần cho lỗi mạng/429."""
    real_model, thinking = _resolve_model(model)
    payload = {"model": real_model, "messages": messages, "max_tokens": max_tokens,
               "temperature": temperature, "stream": False}
    if thinking is not None:
        payload["thinking"] = {"type": "enabled" if thinking else "disabled"}
    if extra:
        payload.update(extra)
    data = json.dumps(payload).encode("utf-8")
    url = API_BASE + "/chat/completions"
    last_err = None
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, data=data, method="POST", headers={
                "Content-Type": "application/json", "Authorization": "Bearer " + _key()})
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                body = json.loads(resp.read().decode("utf-8"))
            if "error" in body:
                raise RuntimeError("API error: " + json.dumps(body["error"], ensure_ascii=False))
            choice = body["choices"][0]
            return {"content": (choice["message"].get("content") or "").strip(),
                    "finish_reason": choice.get("finish_reason"), "usage": body.get("usage", {})}
        except urllib.error.HTTPError as e:
            err = e.read().decode("utf-8", "ignore")
            last_err = "HTTP %s: %s" % (e.code, err[:300])
            if 400 <= e.code < 500 and e.code != 429:   # 4xx (trừ 429) không retry
                raise RuntimeError(last_err)
            time.sleep(2 * (attempt + 1))
        except Exception as e:
            last_err = str(e)
            time.sleep(2 * (attempt + 1))
    raise RuntimeError("Gọi API thất bại sau %d lần: %s" % (retries, last_err))


def _extract_json(text):
    t = text.strip()
    if "```" in t:
        for p in t.split("```"):
            p = p.strip()
            if p.startswith("json"):
                p = p[4:].strip()
            if p.startswith("{") or p.startswith("["):
                t = p
                break
    s, e = t.find("{"), t.rfind("}")
    if s != -1 and e != -1 and e > s:
        t = t[s:e + 1]
    t = re.sub(r",(\s*[}\]])", r"\1", t)
    return json.loads(t)


def chat_json(messages, model=MODEL_FLASH, max_tokens=2000, temperature=0.9):
    """Gọi chat + parse JSON, tự retry nếu content rỗng/cụt."""
    res = chat(messages, model=model, max_tokens=max_tokens, temperature=temperature)
    if res.get("content"):
        try:
            return _extract_json(res["content"])
        except Exception:
            pass
    for _ in range(2):
        max_tokens = min(max_tokens * 2, 30000)
        fix = list(messages) + [{"role": "user", "content":
            "In RA NGAY một object JSON HỢP LỆ duy nhất (compact), bắt đầu bằng { kết thúc bằng }, "
            "KHÔNG kèm lời nào khác, KHÔNG bọc ```."}]
        res = chat(fix, model=model, max_tokens=max_tokens, temperature=0.2)
        if res.get("content"):
            try:
                return _extract_json(res["content"])
            except Exception:
                continue
    raise RuntimeError("Không parse được JSON. Content cuối: %r" % (res.get("content", "")[:200]))


def get_balance():
    """Số dư DeepSeek (USD) — LUẬT: in TRƯỚC và SAU mỗi lần chạy. None nếu lỗi."""
    try:
        req = urllib.request.Request(API_BASE + "/user/balance",
                                     headers={"Authorization": "Bearer " + _key()})
        with urllib.request.urlopen(req, timeout=15) as r:
            d = json.loads(r.read().decode("utf-8"))
        for b in d.get("balance_infos", []):
            if b.get("currency") == "USD":
                return float(b.get("total_balance", 0))
    except Exception:
        pass
    return None


# ═══════════════ TIỆN ÍCH (bê nguyên từ gốc) ═══════════════
def slugify(name):
    s = name.replace("đ", "d").replace("Đ", "D")
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    s = s.lower().strip()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return re.sub(r"-{2,}", "-", s)[:60]


def _worst_run(s):
    """Chuỗi 1-TỪ-lặp-liên-tiếp dài nhất ('Thames Thames...'). Văn thật không bao giờ >5-6."""
    worst = run = 1; prev = None
    for w in s.split():
        if w == prev:
            run += 1
            if run > worst:
                worst = run
        else:
            run = 1; prev = w
    return worst


def _overlap_vs(full, piece, K=12):
    """% cụm 12-từ của PIECE đã có nguyên văn trong FULL — bắt 'hơi sau kể lại nguyên khối hơi trước'."""
    fw = re.sub(r"\s+", " ", full).split(" ")
    pw = re.sub(r"\s+", " ", piece).split(" ")
    if len(fw) < K or len(pw) < K + 20:
        return 0.0
    fset = set(" ".join(fw[j:j + K]) for j in range(len(fw) - K + 1))
    hits = sum(1 for j in range(len(pw) - K + 1) if " ".join(pw[j:j + K]) in fset)
    return hits / (len(pw) - K + 1)


def dup_ratio(core):
    """% ký tự nằm trong CÂU bị lặp nguyên văn (câu >= 40 ký). Cổng cuối > 3% = vứt."""
    sents = re.split(r"(?<=[.!?…])\s+", re.sub(r"\s+", " ", core))
    sents = [s.strip() for s in sents if len(s.strip()) >= 40]
    seen = set(); dup = tot = 0
    for s in sents:
        tot += len(s)
        if s in seen:
            dup += len(s)
        seen.add(s)
    return round(dup / tot * 100, 2) if tot else 0.0


def _extract_core(body):
    """Bóc THÂN TRUYỆN: bỏ [GIỚI THIỆU KÊNH] và [CẢM ƠN], chỉ giữ phần [TRUYỆN]."""
    c = body
    if "[TRUYỆN]" in c:
        c = c.split("[TRUYỆN]", 1)[1]
    if "[CẢM ƠN]" in c:
        c = c.split("[CẢM ƠN]", 1)[0]
    return c.strip()


# ═══════════════ SINH TRUYỆN ═══════════════
def _load_style():
    return open(STYLE_PATH, encoding="utf-8").read() if os.path.exists(STYLE_PATH) else ""


def _sys(n_hoi):
    return (
        "Bạn là NGƯỜI KỂ CHUYỆN audio truyện DRAMA GIA ĐÌNH Việt Nam cho khán giả trung niên/lớn tuổi U45+ "
        "(nghe lúc nghỉ ngơi, việc nhà). Viết NGÔI THỨ NHẤT xưng 'tôi' xuyên suốt, tiếng Việt tự nhiên; "
        "kịch tính 'CĂNG MẠNH' — DRAMA DÀY VÀ GẮT: xung đột nổ sớm, uất ức chồng chất, NHIỀU cú sốc và twist, "
        "nhiều tầng bí mật + phản bội lột dần, cao trào dữ dội vỡ òa/vạch mặt. ĐẨY LIỀU DRAMA CAO. "
        "RANH GIỚI DUY NHẤT: mỗi cú sốc phải có NGUYÊN CỚ cài trước + HẬU QUẢ thật — sốc mạnh mà KHÔNG phi lý/giả trân.\n\n"
        + _load_style() +
        "\n\n=== LUẬT VIẾT NHIỀU HƠI ===\n"
        f"- Truyện viết thành {n_hoi} HƠI nối tiếp, mỗi hơi ~9000 ký tự, bám 1 mốc dàn ý.\n"
        "- HƠI 1: mở bằng [GIỚI THIỆU KÊNH] (1-2 câu hook cảm xúc) rồi [TRUYỆN], vào truyện ngôi tôi.\n"
        "- Hơi sau: viết TIẾP liền mạch NGAY từ chỗ vừa dừng — KHÔNG chào lại, KHÔNG ghi lại nhãn, "
        "TUYỆT ĐỐI KHÔNG lặp lại tình tiết/câu đã kể ở phần trước.\n"
        "- HƠI CUỐI: kết trọn cảm xúc rồi viết [CẢM ƠN] (cảm ơn người nghe + mời đăng ký).\n"
        "- KHÔNG chèn nhãn 'Chương/Phần/Hơi/Tập' trong thân truyện.\n"
        "(LƯU Ý: phần [GIỚI THIỆU KÊNH] và [CẢM ƠN] sẽ bị CẮT BỎ khi lưu — nhưng vẫn viết đúng cấu trúc "
        "để engine bóc phần thân.)"
    )


def gen_premise():
    """DeepSeek tự bịa 1 cốt truyện drama gia đình mới."""
    sys_p = ("Bạn nghĩ CỐT TRUYỆN cho truyện drama gia đình Việt Nam ngôi 'tôi', bi kịch đời thường "
             "(mẹ chồng nàng dâu / thừa kế / vu oan / con riêng / ân oán anh em...), có mâu thuẫn gắt "
             "+ bí mật + cao trào vạch mặt. Trả DUY NHẤT JSON {\"premise\":\"2-3 câu mô tả cốt, tình huống, "
             "nhân vật chính chịu thiệt và kẻ gây oan\"}.")
    d = chat_json([{"role": "system", "content": sys_p},
                   {"role": "user", "content": "Nghĩ 1 cốt truyện MỚI, khác lạ, gợi tò mò."}],
                  model=MODEL_FLASH, max_tokens=800, temperature=1.1)
    return (d or {}).get("premise", "").strip() or "Một người mẹ già bị con dâu vu oan để chiếm căn nhà."


def outline(premise, n_hoi):
    """Dàn ý n_hoi mốc: mở+gieo mầm -> leo thang -> cao trào -> kết công bằng."""
    sys_p = (f"Bạn lập DÀN Ý cho truyện DRAMA GIA ĐÌNH ngôi 'tôi' (~{n_hoi*9000:,} ký tự audio), kịch tính "
             f"'căng vừa'. Chia ĐÚNG {n_hoi} MỐC nối tiếp: mốc 1 mở (đời thường + GIEO mầm xung đột chính "
             "+ cài 1 bí mật/phục bút) -> các mốc giữa phát triển (mâu thuẫn LEO THANG từng nấc, MỖI nấc "
             "đổi quy mô/đối thủ, bí mật hé dần, KHÔNG giậm chân lặp cãi vã) -> mốc áp cuối CAO TRÀO "
             "(sự thật phơi bày/vạch mặt/minh oan - chỗ vỡ òa) -> mốc cuối kết công bằng & ấm (kẻ sai lãnh "
             "hậu quả TỪ CHÍNH lựa chọn của họ, người tốt được đền, lắng chiêm nghiệm). "
             f'Trả DUY NHẤT JSON {{"beats":[{n_hoi} chuỗi]}}, mỗi mốc 1-2 câu, KHÁC nhau rõ.')
    d = chat_json([{"role": "system", "content": sys_p},
                   {"role": "user", "content": f"Cốt truyện: {premise}"}],
                  model=MODEL_FLASH, max_tokens=2200, temperature=0.9)
    beats = [str(b).strip() for b in (d or {}).get("beats", []) if str(b).strip()]
    san = max(3, n_hoi - 2)   # sàn theo n_hoi (mặc định 9 -> sàn 7); --hoi 3 -> sàn 3. Không cứng 5.
    if len(beats) < san:
        raise RuntimeError(f"outline trả {len(beats)} < {san} mốc (yêu cầu {n_hoi})")
    return beats[:n_hoi]


def _clean_writer(text):
    """Dọn nhẹ output: bỏ scaffold '(Hơi N)', dòng thừa. (Rút gọn từ agents.clean_writer_text gốc.)"""
    t = re.sub(r"(?im)^\s*\(?\s*(hơi|phần|đoạn)\s+\d+.*$", "", text)
    t = re.sub(r"\n{3,}", "\n\n", t)
    return t.strip()


def write_body(premise, beats):
    """Viết N hơi nối tiếp — 1 context lớn dần (nhồi HẾT, chống lặp tối đa). GIỮ 3 lớp chống lặp gốc."""
    task0 = (f"CỐT TRUYỆN: {premise}\n\n=== DÀN Ý {len(beats)} MỐC (bám sát, mỗi hơi ~1 mốc) ===\n"
             + "\n".join(f"{i+1}. {b}" for i, b in enumerate(beats)))
    msgs = [{"role": "system", "content": _sys(len(beats))}]
    N = len(beats); full = ""
    for i, beat in enumerate(beats):
        first, last = i == 0, i == N - 1
        if first:
            u = (task0 + f"\n\n⚠️ HƠI 1/{N}: viết [GIỚI THIỆU KÊNH] rồi [TRUYỆN], kể MỐC 1: {beat}\n"
                 "~9000 ký tự, ngôi tôi. DỪNG sau mốc 1 — CHƯA [CẢM ƠN], chưa kể mốc sau.")
        elif last:
            u = (f"HƠI {i+1}/{N}: viết TIẾP liền mạch từ chỗ vừa dừng, kể MỐC {i+1}: {beat}\n"
                 "~9000 ký tự. Đây là hơi CUỐI — kết trọn cảm xúc rồi viết [CẢM ƠN]. "
                 "KHÔNG lặp đoạn đã kể, KHÔNG chào lại, KHÔNG nhãn.")
        else:
            u = (f"HƠI {i+1}/{N}: viết TIẾP liền mạch từ chỗ vừa dừng, kể MỐC {i+1}: {beat}\n"
                 "~9000 ký tự rồi DỪNG — CHƯA [CẢM ƠN]. KHÔNG lặp đoạn đã kể, KHÔNG chào lại, KHÔNG nhãn.")
        # (1) NEO ĐUÔI: nhắc nguyên văn ~180 ký cuối -> model bám đúng chỗ dừng, trị 'kể lại nguyên khối'.
        if not first:
            anchor = re.sub(r"\s+", " ", full[-180:]).strip()
            u += f"\n\n(Truyện vừa dừng ở: «…{anchor}» — viết TIẾP NGAY SAU chỗ đó, TUYỆT ĐỐI không kể lại đoạn đã viết.)"
        # (2) THANG 3 NẤC + (3) RETRY CÓ PHẢN HỒI: nói rõ lỗi vừa mắc, không resample mù.
        piece, defect, u_ok = "", "", u
        for n_att, (temp, extra) in enumerate([(0.9, None), (0.95, None), (1.05, {"frequency_penalty": 0.4})]):
            u_try = u if not defect else (
                u + f"\n\n⚠️ Bản nháp trước bị VỨT vì: {defect}. Viết lại hơi này — nội dung MỚI, nối liền mạch, không lặp.")
            cand = chat(msgs + [{"role": "user", "content": u_try}],
                        model=MODEL, max_tokens=9000, temperature=temp, extra=extra)["content"]
            if len(cand) > len(piece):
                piece = cand
            if _worst_run(cand) >= 12:
                defect = "LẶP MỘT TỪ liên tục (degenerate)"
            elif _overlap_vs(full, cand) > 0.05:
                defect = "KỂ LẠI nguyên khối đã viết ở phần trước"
            elif len(cand) < 4000:
                defect = "quá ngắn, cụt giữa chừng"
            else:
                piece, u_ok = cand, u_try
                break
            print(f"  hơi {i+1} nấc {n_att+1}: {defect} — {'thử nấc sau' if n_att < 2 else 'HẾT NẤC'}", flush=True)
        else:
            if _worst_run(piece) >= 12 or _overlap_vs(full, piece) > 0.05:
                raise RuntimeError(f"hơi {i+1} degenerate/lặp khối sau 3 nấc — vứt truyện")
        msgs.append({"role": "user", "content": u_ok})
        if not first:
            piece = re.sub(r"^\s*\[(GIỚI THIỆU KÊNH|TRUYỆN)\]\s*", "", piece.lstrip())
        msgs.append({"role": "assistant", "content": piece})
        full += ("\n\n" if full else "") + piece
        print(f"  hơi {i+1}/{N}: {len(piece):,} ký tự (tổng {len(full):,})", flush=True)
        if not last and "[CẢM ƠN]" in piece:
            break
    if "[CẢM ƠN]" not in full:
        msgs.append({"role": "user", "content":
                     "Truyện đã kết trọn. CHỈ viết khối [CẢM ƠN] 3-5 câu cảm ơn người nghe + mời đăng ký. KHÔNG kể thêm."})
        tail = chat(msgs, model=MODEL, max_tokens=800, temperature=0.8)["content"]
        mm = re.search(r"\[CẢM ƠN\].*", tail, re.S)
        full += "\n\n" + (mm.group(0) if mm else "[CẢM ƠN]\n" + tail.strip())
    return _clean_writer(full)


def title_of(core):
    """Tên truyện 4-8 từ để đặt slug file."""
    try:
        d = chat_json([{"role": "system", "content":
            "Đặt TÊN truyện drama gia đình 4-8 từ, cảm xúc/gợi tò mò, bám nội dung, KHÔNG số. JSON {\"ten\":\"...\"}"},
                       {"role": "user", "content": core[:2500]}],
                      model=MODEL_FLASH, max_tokens=120, temperature=0.8)
        t = (d or {}).get("ten", "").strip()
        if t:
            return t
    except Exception:
        pass
    return "Chuyen Doi"


def _count_truyen():
    return len([f for f in os.listdir(OUT_DIR) if f.endswith(".md")]) if os.path.isdir(OUT_DIR) else 0


def main():
    args = sys.argv[1:]
    n_hoi = N_HOI_DEFAULT
    if "--hoi" in args:
        i = args.index("--hoi")
        n_hoi = int(args[i + 1])
        del args[i:i + 2]
    premise = " ".join(args).strip() or None

    os.makedirs(OUT_DIR, exist_ok=True)
    bal0 = get_balance()
    print("Số dư DeepSeek: $%.2f" % bal0 if bal0 is not None else "Số dư: (không đọc được)", flush=True)

    if not premise:
        print("→ Không nhập cốt — DeepSeek tự bịa...", flush=True)
        premise = gen_premise()
    print(f"CỐT: {premise[:120]}", flush=True)
    print(f"→ Dàn ý {n_hoi} mốc...", flush=True)
    beats = outline(premise, n_hoi)
    print(f"→ Viết {len(beats)} hơi...", flush=True)
    body = write_body(premise, beats)

    core = _extract_core(body)            # CHỈ THÂN TRUYỆN (bỏ chào kênh + cảm ơn)
    d = dup_ratio(core)
    if d > 3.0 or _worst_run(core) >= 12:  # CỔNG CUỐI — giữ nguyên như gốc
        print(f"⛔ CỔNG CUỐI vứt: dup {d}% / run {_worst_run(core)} — không lưu. Chạy lại để sinh con khác.", flush=True)
        sys.exit(2)

    title = title_of(core)
    slug = slugify(title) or ("truyen-" + time.strftime("%Y%m%d-%H%M%S"))
    out = os.path.join(OUT_DIR, slug + ".md")
    n = 1
    while os.path.exists(out):            # không đè file trùng tên
        out = os.path.join(OUT_DIR, f"{slug}-{n}.md"); n += 1
    open(out, "w", encoding="utf-8").write(core)

    bal1 = get_balance()
    chi = (bal0 - bal1) if (bal0 and bal1) else None
    print(f"\n✅ XONG: {title}", flush=True)
    print(f"   {len(core):,} ký tự (~{len(core)//926} phút audio) · dup {d}% → {out}", flush=True)
    if chi is not None:
        print(f"   Chi phí ~${chi:.4f} · số dư còn $%.2f" % bal1, flush=True)

    # ── TỰ MỞ RỘNG DNA mỗi 20 truyện ──
    tong = _count_truyen()
    if tong > 0 and tong % HOC_DNA_MOI == 0:
        hoc = os.path.join(APP, "hoc_dna.py")
        if os.path.exists(hoc):
            print(f"\n🧬 Đã có {tong} truyện — tự MỞ RỘNG DNA (đọc lại truyện + search mạng)...", flush=True)
            try:
                subprocess.call([sys.executable, hoc])
            except Exception as e:
                print(f"   (học DNA lỗi, bỏ qua: {e})", flush=True)


if __name__ == "__main__":
    main()
