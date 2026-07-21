# Viết Truyện — engine sinh truyện drama gia đình dài

Công cụ dòng lệnh tự viết **thân truyện** drama gia đình Việt Nam dài (ngôi "tôi", ~1.5 giờ audio nếu đọc),
bằng DeepSeek API. Chỉ ra **file truyện `.md`** — không audio, không thumbnail, không gì khác.

Ra đúng **phần thân truyện** (đã tự cắt bỏ lời chào kênh đầu và lời cảm ơn cuối).

---

## Cài đặt (1 lần)

Cần **Python 3** (bản nào cũng được). Không cần cài thêm thư viện gì — engine gọi API bằng thư viện chuẩn.

```bash
# 1. Tải repo về
git clone <link-repo-github>
cd viet-truyen-share

# 2. Tạo file .env và điền key DeepSeek của bạn
cp .env.example .env
#    rồi mở .env, điền:  DEEPSEEK_API_KEY=sk-xxxxx
#    (mua key tại https://platform.deepseek.com)
```

---

## Viết truyện

```bash
# Tự nhập cốt truyện (khuyên dùng — kiểm soát được nội dung):
python3 viet_truyen.py "Con dâu vu oan mẹ chồng ăn cắp tiền để chiếm căn nhà"

# Không nhập gì -> DeepSeek tự nghĩ cốt:
python3 viet_truyen.py

# Truyện DÀI HƠN (mặc định 9 hơi ~80k ký tự; kéo lên tùy ý):
python3 viet_truyen.py --hoi 12 "cốt truyện của bạn..."
python3 viet_truyen.py --hoi 15
```

Truyện ra tại: **`truyen/<tên-truyện>.md`**

Mỗi truyện tốn rất ít (khoảng vài xu tiền DeepSeek). Engine tự in số dư trước và sau khi chạy.

---

## Chống lặp (quan trọng)

Engine có **3 lớp chống lặp** (giữ nguyên từ bản gốc đã chạy hàng nghìn truyện):

1. **Mỗi hơi 3 nấc**: nếu một hơi bị lặp một từ liên tục, hoặc kể lại nguyên khối đã viết, hoặc quá ngắn
   → tự viết lại (báo rõ lỗi cho model, tối đa 3 lần).
2. **Neo đuôi**: nhắc lại ~180 ký tự cuối vào mỗi lần viết tiếp → model bám đúng chỗ dừng, không kể lại.
3. **Cổng cuối**: nếu cả truyện có > 3% câu bị lặp nguyên văn → **vứt, không lưu** (chạy lại để ra con khác).

Truyện càng dài rủi ro lặp càng cao, nên 3 lớp này luôn bật.

---

## Tự mở rộng "DNA" (tự học cách viết hay hơn)

Bí quyết viết truyện nằm trong `style-drama.md` + `memory/dna_cau_huyet.md` + `memory/don_danh_library.md`.

Cứ **mỗi 20 truyện**, engine tự chạy `hoc_dna.py`:
- Đọc lại ~16 truyện gần nhất bạn đã viết.
- (Tùy chọn) search xu hướng drama trên mạng — chỉ khi bạn điền `TAVILY_API_KEY` vào `.env`; không có thì bỏ qua.
- DeepSeek chưng cất ra công thức/mô-típ mới → **nối vào `memory/dna_cau_huyet.md` + `style-drama.md`** để truyện sau dùng ngay.

Trước mỗi lần bồi, nó tự **backup** (`*.bak-<thời gian>`) — nếu học ra thứ dở, khôi phục bằng cách copy lại từ file `.bak`.

Chạy tay lúc nào cũng được:
```bash
python3 hoc_dna.py          # học ngay từ ~16 truyện gần nhất
python3 hoc_dna.py --so 24  # đọc 24 truyện gần nhất
```

---

## Cấu trúc

```
viet_truyen.py            engine sinh truyện (chạy cái này)
hoc_dna.py                tự mở rộng DNA
style-drama.md            phong cách viết (nạp vào mỗi truyện)
memory/dna_cau_huyet.md   công thức lõi truyện drama
memory/don_danh_library.md thư viện "đòn" drama
truyen/                   truyện .md sinh ra ở đây
.env                      key của bạn (KHÔNG đẩy lên GitHub)
```

---

## Lưu ý

- **Key là của bạn** — tự mua, tự điền vào `.env`. File `.env` đã được `.gitignore` chặn, không lên GitHub.
- Model dùng: `deepseek-chat` (mode không suy nghĩ) — rẻ và nhanh, đúng như bản gốc.
- Nếu DeepSeek báo lỗi hết tiền (HTTP 402) giữa chừng → nạp thêm tiền vào tài khoản DeepSeek.
