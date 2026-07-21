#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
HỌC DNA — tự MỞ RỘNG "gen" viết truyện: đọc lại các truyện đã viết + (tùy chọn) search xu hướng drama
trên mạng -> DeepSeek chưng cất thành CÔNG THỨC MỚI -> nối vào memory/dna_cau_huyet.md + style-drama.md.

  python3 hoc_dna.py            # đọc ~16 truyện gần nhất, học, bồi vào DNA
  python3 hoc_dna.py --so 24    # đọc 24 truyện gần nhất

viet_truyen.py tự gọi file này sau mỗi 20 truyện. Chạy tay lúc nào cũng được.

An toàn: TRƯỚC khi bồi, tự BACKUP dna_cau_huyet.md + style-drama.md (đuôi .bak-<thời gian>) — học trật
thì khôi phục bằng cách copy lại từ bản .bak.
Search mạng chỉ chạy nếu có TAVILY_API_KEY trong .env; không có -> bỏ qua, vẫn học từ truyện.
"""
import os, sys, re, time, json, glob, urllib.request, urllib.error

APP = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(APP, "truyen")
DNA_PATH = os.path.join(APP, "memory", "dna_cau_huyet.md")
STYLE_PATH = os.path.join(APP, "style-drama.md")

# Dùng lại client + key của viet_truyen.py (cùng thư mục) — khỏi lặp code gọi API.
sys.path.insert(0, APP)
import viet_truyen as VT

SO_TRUYEN_DOC = 16   # số truyện gần nhất đọc lại mỗi lần học


def _search_web(query, k=5):
    """Search Tavily (nếu có key). Trả list đoạn tóm tắt, hoặc [] nếu không có key/lỗi."""
    key = VT._env("TAVILY_API_KEY")
    if not key:
        return []
    try:
        data = json.dumps({"api_key": key, "query": query, "max_results": k,
                           "search_depth": "basic"}).encode("utf-8")
        req = urllib.request.Request("https://api.tavily.com/search", data=data,
                                     headers={"Content-Type": "application/json"}, method="POST")
        with urllib.request.urlopen(req, timeout=30) as r:
            d = json.loads(r.read().decode("utf-8"))
        return [x.get("content", "")[:500] for x in d.get("results", []) if x.get("content")]
    except Exception as e:
        print(f"   (search web lỗi, bỏ qua: {e})", flush=True)
        return []


def _doc_truyen_gan_nhat(n):
    """Đọc n truyện .md mới nhất (theo mtime). Trả list (tên, 3500 ký đầu) để không nhồi quá dài."""
    files = sorted(glob.glob(os.path.join(OUT_DIR, "*.md")), key=os.path.getmtime, reverse=True)[:n]
    out = []
    for f in files:
        try:
            out.append((os.path.basename(f), open(f, encoding="utf-8").read()[:3500]))
        except Exception:
            pass
    return out


def _backup(path):
    if os.path.exists(path):
        bak = path + ".bak-" + time.strftime("%Y%m%d-%H%M%S")
        open(bak, "w", encoding="utf-8").write(open(path, encoding="utf-8").read())
        print(f"   backup: {os.path.basename(bak)}", flush=True)


def hoc(n_doc=SO_TRUYEN_DOC):
    truyen = _doc_truyen_gan_nhat(n_doc)
    if len(truyen) < 3:
        print(f"⚠ Mới có {len(truyen)} truyện — chưa đủ để học DNA (cần >=3). Bỏ qua.", flush=True)
        return

    print(f"🧬 HỌC DNA từ {len(truyen)} truyện gần nhất...", flush=True)
    bal0 = VT.get_balance()
    if bal0 is not None:
        print("   Số dư DeepSeek: $%.2f" % bal0, flush=True)

    # (1) search xu hướng ngoài (tùy chọn)
    web = _search_web("mô típ truyện drama gia đình Việt Nam audio đang hot xu hướng", k=5)
    web_block = ("\n\n=== XU HƯỚNG NGOÀI (search web) ===\n" + "\n---\n".join(web)) if web else ""
    print(f"   search web: {'có ' + str(len(web)) + ' nguồn' if web else 'bỏ qua (không có Tavily key)'}", flush=True)

    # (2) chưng cất từ truyện đã viết + xu hướng
    mau = "\n\n".join(f"### Truyện: {ten}\n{noi}" for ten, noi in truyen)
    sys_p = (
        "Bạn là BIÊN TẬP trưởng chuyên truyện drama gia đình Việt Nam. Đọc các truyện MẪU dưới đây (do chính "
        "engine này viết) + xu hướng ngoài, rút ra CÔNG THỨC/MÔ-TÍP MỚI đáng bồi vào cẩm nang DNA để truyện "
        "SAU hay hơn, ĐA DẠNG hơn, ít lặp mô típ hơn. CHỈ nêu điều CỤ THỂ, dùng được ngay (cách cài phục bút "
        "mới, kiểu cao trào mới, tuyến nhân vật mới, lỗi lặp cần tránh) — KHÔNG nói chung chung, KHÔNG khen sáo. "
        "Trả DUY NHẤT JSON {\"dna_moi\":[3-6 gạch đầu dòng ngắn gọn, mỗi cái 1-2 câu, actionable]}.")
    try:
        d = VT.chat_json([{"role": "system", "content": sys_p},
                          {"role": "user", "content": mau[:24000] + web_block}],
                         model=VT.MODEL_FLASH, max_tokens=2000, temperature=0.9)
    except Exception as e:
        print(f"⛔ Chưng cất DNA lỗi: {e} — không bồi gì.", flush=True)
        return
    dna_moi = [str(x).strip() for x in (d or {}).get("dna_moi", []) if str(x).strip()]
    if not dna_moi:
        print("⚠ Không rút được DNA mới lần này. Bỏ qua.", flush=True)
        return

    # (3) bồi vào file DNA (backup trước) — GIỐNG của mình: nối thẳng, dùng ngay
    block = (f"\n\n## DNA học thêm ({time.strftime('%Y-%m-%d %H:%M')}, từ {len(truyen)} truyện"
             f"{' + web' if web else ''})\n"
             + "\n".join(f"- {x}" for x in dna_moi) + "\n")

    _backup(DNA_PATH)
    with open(DNA_PATH, "a", encoding="utf-8") as f:
        f.write(block)
    print(f"   ✔ bồi {len(dna_moi)} điều mới vào memory/dna_cau_huyet.md", flush=True)

    # style-drama.md là bản engine ĐỌC mỗi lần viết — bồi bản rút gọn vào đây để truyện sau dùng NGAY
    _backup(STYLE_PATH)
    with open(STYLE_PATH, "a", encoding="utf-8") as f:
        f.write(block)
    print(f"   ✔ cập nhật style-drama.md (truyện sau dùng ngay)", flush=True)

    for x in dna_moi:
        print(f"     • {x}", flush=True)
    print("🧬 XONG học DNA.", flush=True)


def main():
    n = SO_TRUYEN_DOC
    if "--so" in sys.argv:
        n = int(sys.argv[sys.argv.index("--so") + 1])
    hoc(n)


if __name__ == "__main__":
    main()
