All evidence confirmed. The tone principle ("thắng bằng sự thật/lòng tự trọng, không đánh ghen/trả thù cay nghiệt") and the "gậy ông đập lưng ông" insight are pervasive across `diem_dat_gia`. Now producing the finalized document.

# Thư viện "đòn" drama (có khuôn lặp giữa các truyện)

> Bộ nhớ kỹ thuật cho AI viết truyện audio drama gia đình Việt Nam, kênh "Sau Cơn Mưa" / "Chuyện Gia Đình Audio".
> Hai nguồn nền: (1) Bộ quy tắc tác giả mục 1–35 trong `Kể-Chuyện.txt`; (2) Dữ liệu bóc tách 16 truyện mẫu trong `extractions_16truyen.json` (NGUỒN SỰ THẬT).
>
> **Quy ước trích dẫn:** mọi ví dụ đều ghi rõ tên truyện trong ngoặc và đã đối chiếu đúng object `ten_truyen` của truyện đó. Không trộn chi tiết giữa các truyện.
>
> **Lưu ý về "đòn nợ giả":** dữ liệu thực KHÔNG dùng motif "nợ bịa hoàn toàn từ trên trời". Tiền/nợ trong 16 truyện luôn là **tiền có thật bị dùng sai mục đích** (rút tiền học, bán vàng cưới, vay tiền dưỡng già để nuôi nhân tình / cứu em chồng). Trường hợp "nợ hơn một tỷ" trong *quyển học bạ* và "công việc làm ăn khó khăn" trong *tưởng chồng nghèo* là **cái cớ bịa để ép bán nhà**, nhưng dòng tiền bị moi ra thì có thật. Hãy viết theo đúng tinh thần đó.

---

## 16 truyện nền (để tra cứu nhanh khi gán ví dụ)

| # | ten_truyen | Người kể | Vật trục | Phản diện chính | Bằng chứng cao trào |
|---|---|---|---|---|---|
| 1 | bát canh rau ngót | con gái út (Thắm) | cà mèn canh + cuốn sổ bìa xanh | anh cả Thành (rồi hối lỗi) | sổ bìa xanh mẹ ghi tiền cho hai anh |
| 2 | bữa cơm cuối cùng | vợ (Hạnh) | mâm cơm nguội + hồ sơ xanh | mẹ chồng bà Phượng | giấy chuyển khoản, hóa đơn vàng cưới, sao kê + ghi âm |
| 3 | chiếc máy khâu cũ | mẹ thợ may (Nhung) | chiếc máy khâu + căn phòng khóa | mẹ vợ bà Lệ | sổ bìa nâu, biên nhận viện phí, bộ đồ sơ sinh, nhân chứng ông Tư |
| 4 | chiếc tủ gỗ | con dâu (Hạnh) | chiếc tủ gỗ đáy hai lớp | em chồng Thủy (di chúc giả) | di chúc công chứng, sổ ghi công, lá thư mẹ chồng |
| 5 | chiếc vòng vàng | vợ (Mai) | chiếc vòng vàng khắc "Mẹ - Mai, 2008" | chồng Hưng + mẹ chồng bà Lành | tin nhắn trên máy tính bảng cũ + ảnh cưới |
| 6 | chuyến xe đêm | con dâu (Oanh) | túi vải hoa + phong bì nâu | mẹ chồng bà Lợi | giấy bán đất, giấy vay 320 triệu (nhân chứng bác Dưỡng) |
| 7 | cuốn sổ xanh | mẹ chồng (Lệ) | cuốn sổ bìa xanh | con trai Quang | cuốn sổ ghi Quang lấy tiền + giấy nhắc nợ 120 triệu |
| 8 | lá thư không người nhận | con gái (Diệu Thu) | lá thư cuối + hộp thiếc | chồng Tấn Lộc | sổ phát bưu phẩm (ký nhận: Lộc) + giấy nộp 82 triệu (nhân chứng ông Nhuận, chị Thục) |
| 9 | mã otp của mẹ | mẹ góa (Lành) | điện thoại cũ của chồng quá cố | con trai Cường + con dâu Loan | sao kê + email biến động số dư trên điện thoại cũ |
| 10 | người phụ nữ dọn rác | lao công (Hòa) | cuốn sổ bìa xanh ghi đồ nhặt-trả | cư dân Yến (vu oan) | camera hành lang dịch vụ + cuốn sổ (nhân chứng chú Lâm, bé Na) |
| 11 | người đàn bà bán xôi | mẹ nuôi (Mộc) | chiếc khăn len vàng thêu T.V | mẹ ruột bà Vân | khăn + giấy + nhân chứng cô Hạnh hộ sinh, bác sĩ Tường |
| 12 | nhịn 15 năm | vợ (Lan) | di ảnh bố chồng + ngày giỗ | chồng Hùng + mẹ chồng | sao kê 120 triệu + tin nhắn máy tính bảng (manh mối: bảo vệ, camera hầm xe) |
| 13 | quyển học bạ | vợ (Hạnh) | quyển học bạ con gái Mai | chồng Quân + mẹ chồng bà Lý | sao kê 480 triệu, tờ rơi căn A12, tin nhắn máy tính bảng |
| 14 | tấm ảnh cũ | vợ (Lan) | tấm ảnh gia đình + biên nhận giấu sau khung | chồng Minh + mẹ chồng bà Hạnh | biên nhận 230 triệu sau khung ảnh + sao kê 270 triệu + camera thang máy (bảo vệ chú Lâm) |
| 15 | tờ lịch cũ của bố | con gái (Viên) | tờ lịch cũ bị gạch + cuốn sổ bìa xanh | (không có phản diện — đòn nhân quả "vô tâm") | tờ lịch chi chít ngày con hứa bị gạch chì |
| 16 | tưởng chồng nghèo | vợ kế toán (Hạnh) | đôi bông tai mẹ tặng | chồng Quân + mẹ chồng | sao kê 3 khoản + ảnh Quân-Linh + tin nhắn (máy tính bảng con quên đăng xuất) |

---

# PHẦN A — THƯ VIỆN ĐÒN THEO NHÓM

Mỗi đòn gồm: **TÊN — Tình huống — Cách GÀI — Cách BÙNG/trả — Hiệu ứng (nước mắt/tức) — Ví dụ (truyện cụ thể, đối chiếu extractions).**

## NHÓM 1 — MÂU THUẪN GIA ĐÌNH

### A1. Đòn "người nhà khi cần hy sinh, người ngoài khi chia phần"
- **Tình huống:** Nữ chính làm dâu/ở rể nhiều năm, bị nhà chồng dùng hai chuẩn mực: lúc cần sức người thì gọi "người nhà", lúc động tới tài sản thì gọi "người ngoài".
- **GÀI:** Mở truyện bằng câu đón dâu ngọt: bà mẹ chồng nói "Từ nay con là người nhà mình rồi". Cho nữ chính tin và ấm lòng.
- **BÙNG/trả:** Đặt câu vạch chuẩn kép ngay cao trào, dạng song song "khi… / khi…".
- **Hiệu ứng:** Tức + cay (uất vì sự hy sinh bị coi rẻ).
- **Ví dụ (*tấm ảnh cũ*):** mở bằng "Từ nay con là người nhà mình rồi, Lan ạ", cao trào My hỏi "Mẹ ơi, mẹ có phải người nhà mình không?" và Lan chốt: *"Con là người nhà khi phải hy sinh, nhưng là người ngoài khi cần công bằng, đúng không mẹ?"* (đối chiếu cau_tu_dac_trung *tấm ảnh cũ*).

### A2. Đòn "thiên vị tình thương" (mẹ thương lệch / mẹ chồng bênh con ruột)
- **Tình huống:** Người được thương nhất lại là kẻ phụ bạc; người ở gần chăm sóc lại bị quên.
- **GÀI:** Cho thấy mẹ ưu ái người ở xa; người ở gần lặng lẽ gánh việc.
- **BÙNG/trả:** Người bị quên không trách, nhưng một câu của mẹ lật ngược nhận thức.
- **Hiệu ứng:** Thương + nghẹn.
- **Ví dụ (*bát canh rau ngót*):** bà Hòa đưa anh cả Thành 80 triệu mua chung cư (ghi trong sổ: *"Tiền đưa thằng Thành mua chung cư: 80 triệu… Nó bảo mượn tạm… Không cần nhắc, sợ con khó xử."*), còn anh hai Quý thì hay về mượn tiền mẹ giấu vợ; câu trục *"Vì con ở gần mẹ, mẹ mới hay quên con cũng cần được thương"* và *"Mẹ cứ nghĩ thương đều là được. Nhưng mẹ thương kiểu gì cũng làm một đứa tủi"* (cau_tu_dac_trung *bát canh rau ngót*). LƯU Ý: con số verbatim chỉ là 80 triệu cho Thành; với Quý dữ liệu chỉ ghi "hay về mượn tiền", không có con số — đừng gán số cho Quý.

### A3. Đòn "im lặng của người chồng đứng về phía mẹ"
- **Tình huống:** Chồng nhu nhược không bảo vệ vợ trước mẹ/em mình; sự im lặng nói lên việc anh ta không thấy cần bảo vệ vợ.
- **GÀI:** Lặp những lần chồng cúi đầu, gắp rau cho em, không lên tiếng.
- **BÙNG/trả:** Tả "im lặng đau hơn cái tát" rồi nữ chính gọi tên bản chất.
- **Hiệu ứng:** Tức âm ỉ.
- **Ví dụ:** *bữa cơm cuối cùng* — *"Minh không trả lời. Sự im lặng ấy còn đau hơn cả một cái tát."*; *quyển học bạ* — *"có nhiều sự im lặng không phải vì khó xử, mà vì họ thấy mình không cần phải bảo vệ vợ."*; *chiếc tủ gỗ* — *"Anh im lặng. Sự im lặng ấy còn đau hơn một câu trả lời."* (cả ba đối chiếu cau_tu_dac_trung tương ứng).

## NHÓM 2 — BÍ MẬT / NGOẠI TÌNH

### B1. Đòn "dấu hiệu phản bội đầu tiên: điện thoại + về muộn + mùi nước hoa lạ"
- **Tình huống:** Chồng bắt đầu úp màn hình điện thoại / ra ban công nghe máy, về muộn, áo vương mùi nước hoa lạ.
- **GÀI:** Rải 2–3 dấu hiệu rất nhỏ ở đoạn đầu, để nữ chính tự gạt đi.
- **BÙNG/trả:** Các dấu hiệu được nhặt lại làm "mảnh ghép" tự xếp thành sự thật khi có sao kê/tin nhắn.
- **Hiệu ứng:** Cấn → tức dần.
- **Ví dụ:** *tưởng chồng nghèo* (úp điện thoại, ra ban công nghe máy, mùi nước hoa lạ, gạt là "suy diễn"); *nhịn 15 năm* (úp màn hình, "em cứ hay để ý linh tinh"); *quyển học bạ* (úp điện thoại, màn hình hiện chữ "V", ra ban công nghe). (Xem mục Khuôn lặp #1, #7.)

### B2. Đòn "kẻ thứ ba được mời vào nhà bằng danh nghĩa lễ nghĩa"
- **Tình huống:** Nhân tình được kéo vào không gian thiêng (đám giỗ, bữa cơm họ) dưới vỏ "phụ giúp".
- **GÀI:** Mẹ chồng đề nghị để "cô ấy" đặt cỗ, tiếp khách; nữ chính giả vờ đồng ý.
- **BÙNG/trả:** Nữ chính dùng chính ngày thiêng đó để lật bài; gắn tội "bất hiếu" ngược lại kẻ chủ mưu.
- **Hiệu ứng:** Tức cao độ → hả hê.
- **Ví dụ:** *nhịn 15 năm* — mẹ chồng để Mai đặt cỗ giỗ bố, Lan chốt *"Bất hiếu là lấy ngày giỗ của bố để đưa người phụ nữ khác vào nhà con dâu mình"* (cau_tu_dac_trung *nhịn 15 năm*); *chiếc vòng vàng* — nhân tình Vy được mẹ chồng mời tới đám giỗ bố chồng.

### B3. Đòn "kỷ vật của vợ xuất hiện trên người tình"
- **Tình huống:** Món đồ riêng của nữ chính (chồng nói đã bán) lại nằm trên tay/cổ nhân tình.
- **GÀI:** Chồng mượn vòng "cầm tạm", thề độc; rồi báo "anh bán rồi".
- **BÙNG/trả:** Nữ chính nhận ra món đồ qua chi tiết nhận dạng (móc lệch); dùng ảnh cưới + tin nhắn xác minh, chất vấn giữa bàn.
- **Hiệu ứng:** Sốc → uất → hả hê.
- **Ví dụ (*chiếc vòng vàng*):** chồng Hưng nói đã bán chiếc vòng mẹ ruột tặng; Mai thấy "chiếc vòng có móc lệch quen thuộc" trên tay Vy; bằng chứng là tin nhắn Hưng gửi Vy *"Quý thì sao. Giờ anh tặng em rồi."* + ảnh cưới phóng to (đối chiếu beats + cau_tu_dac_trung *chiếc vòng vàng*). LƯU Ý: đây là **chiếc vòng vàng**, không phải bông tai; bông tai thuộc *tưởng chồng nghèo* và *người đàn bà bán xôi*.

### B4. Đòn "che giấu tin để trục lợi" (biến thể ngoại tình/tài chính)
- **Tình huống:** Người trong nhà giấu một tin quan trọng để giữ lợi ích riêng, đẩy nạn nhân vào tội oan.
- **GÀI:** Người chồng ghét thư từ / hay cau có khi nhắc tới việc về quê; ký nhận thay bưu phẩm.
- **BÙNG/trả:** Tài liệu cũ (lá thư) trở về, lộ chữ ký nhận thay + giấy nộp tiền.
- **Hiệu ứng:** Đau (oan 10 năm) → vỡ òa khi minh oan.
- **Ví dụ (*lá thư không người nhận*):** chồng Tấn Lộc giấu tin mẹ vợ bệnh và nuốt 82 triệu mẹ gửi; Thu mang tiếng bất hiếu 10 năm; bằng chứng: sổ phát bưu phẩm ký nhận tên Lộc + giấy nộp tiền nội dung "Gửi Thu, mẹ Cúc" (beats *lá thư không người nhận*).

## NHÓM 3 — TIỀN BẠC / TÀI SẢN

### C1. Đòn "tiền có thật bị dùng sai mục đích" (xương sống tài chính của kênh)
- **Tình huống:** Nữ chính lần lượt bán vàng cưới → rút tiền học của con → vay tiền dưỡng già của mẹ để "cứu" chồng; thực chất nuôi nhân tình / mua nhà cho người khác.
- **GÀI:** Mỗi lần đưa tiền là một nấc ức chế; chồng/ mẹ chồng phủi công ("vàng đeo tai làm gì khi nhà đang nợ").
- **BÙNG/trả:** Sao kê (vì nữ chính làm kế toán, ghi chép kỹ) phơi từng dòng tiền chảy về nhân tình/căn hộ.
- **Hiệu ứng:** Tức nghẹt → hả hê khi lật.
- **Ví dụ (*tưởng chồng nghèo*):** Hạnh (kế toán) bán đôi bông tai cưới (100 triệu), rút sổ học của con, vay 200 triệu tiền dưỡng già của mẹ; tiền chảy vào căn hộ 1806 An Phú cho nhân tình Linh. Câu chốt *"Anh muốn em ký để nhà này yên, hay để căn 1806 ở An Phú yên?"* (cau_tu_dac_trung *tưởng chồng nghèo*). Tương tự *quyển học bạ*: 480 triệu tiền học con chảy về căn A12 cho nhân tình Vy đang mang thai.
- **KHÔNG dùng:** kiểu "anh ta lấy hết tiền của tôi" mơ hồ, hoặc nợ bịa hoàn toàn không có dòng tiền thật.

### C2. Đòn "vũ khí hóa quyền sở hữu nhà"
- **Tình huống:** Nhà đứng tên chồng / nhà bên nội được dùng làm vũ khí hạ thấp: "ở nhờ", "ăn nhờ", "nhà của thằng…", "hương hỏa bên này".
- **GÀI:** Gài sớm việc "để chồng đứng tên cho thuận tiện vay ngân hàng".
- **BÙNG/trả:** Nữ chính chứng minh phần góp bằng giấy tờ; chốt bằng câu về lòng tự trọng.
- **Hiệu ứng:** Uất → giải tỏa.
- **Ví dụ:** *bữa cơm cuối cùng* — để chồng đứng tên "cho thuận tiện vay ngân hàng", câu chốt *"…ở trong một căn nhà mà ngày nào cũng phải xin người ta cho mình được làm người"*; *chuyến xe đêm* — chồng gọi mẹ vợ là "ở nhờ", *"Một căn nhà không phải cứ có con ở trong đó thì nó thành nhà của con đâu Oanh"*; *nhịn 15 năm* — "nhà của thằng Hùng… là hương hỏa bên này". (Xem Khuôn lặp #13.)

### C3. Đòn "bí mật nợ ngược" (kẻ khinh người nghèo hóa ra là con nợ)
- **Tình huống:** Nhà chồng luôn vênh váo "nhà ba tầng đất tổ tiên", coi thường nhà ngoại nghèo; thật ra chính họ đang nợ tiền nhà ngoại.
- **GÀI:** Gài chiếc túi/phong bì mẹ ruột để lại; gài niềm tự hào căn nhà của mẹ chồng.
- **BÙNG/trả:** Trải giấy bán đất + giấy vay tiền trước cả họ, chất vấn "đã trả đồng nào chưa".
- **Hiệu ứng:** Tức → hả hê lật kèo.
- **Ví dụ (*chuyến xe đêm*):** mẹ ruột Oanh bán đất phòng thân, cho vay 320 triệu để chính bà Lợi + Thành giữ căn nhà ba tầng; Oanh trải ba tờ giấy trước họ, chất vấn "chín năm qua anh đã trả đồng nào chưa", bác Phúc đọc giấy mặt tối lại (beats *chuyến xe đêm*).

### C4. Đòn "tiền dưỡng già bị rút sạch bằng chính OTP của mẹ"
- **Tình huống:** Con chiếm app ngân hàng của mẹ, dùng OTP rút tiền dưỡng già rồi vu mẹ lẫn, đổ tội người thân khác.
- **GÀI:** Con cài app, đặt mật khẩu, "mẹ cứ để con lo"; mỗi lần điện thoại reo con cầm trước.
- **BÙNG/trả:** Sao kê đầy đủ + điện thoại cũ của chồng quá cố vẫn nhận email biến động số dư (con quên đổi).
- **Hiệu ứng:** Đau (mất con hơn mất tiền) → lạnh, dứt khoát.
- **Ví dụ (*mã otp của mẹ*):** câu mở *"…dùng chính mật khẩu điện thoại của mẹ để rút cạn tiền dưỡng già, thì nỗi đau ấy nên gọi là mất tiền, hay mất con?"*; chốt *"…tuổi già còn cần một chiếc điện thoại tự mình cầm, một mã OTP tự mình giữ, và một lòng tự trọng không giao cho ai bảo quản hộ."* (cau_tu_dac_trung *mã otp của mẹ*).

## NHÓM 4 — VU OAN / PHẢN ĐÒN

### D1. Đòn "vu trộm rồi bắt lục túi giữa chốn đông người"
- **Tình huống:** Người thấp cổ bé họng bị vu lấy trộm, bị làm nhục công khai (lục túi giữa sảnh).
- **GÀI:** Gài định kiến khinh người làm thuê + một cuốn sổ tự lập ghi việc tử tế (đồ nhặt-trả).
- **BÙNG/trả:** Camera lộ thủ phạm thật; nạn nhân đặt cuốn sổ lên bàn, đòi xin lỗi công khai (không cần giàu lên, chỉ đòi danh dự).
- **Hiệu ứng:** Uất nhục → hả hê có kiểm soát (kết "đắng-ngọt").
- **Ví dụ (*người phụ nữ dọn rác*):** Hòa bị Yến vu lấy mất **phong bì đỏ đựng hơn 40 triệu** viện phí, bị ép lục túi, lục xe rác giữa đại sảnh; camera hành lang dịch vụ lúc 17h42 lộ Nam (con Yến) lẻn vào phòng cộng đồng, **nhét vật màu đỏ vào áo khoác** (sau khai nợ cá độ bóng đá); Hòa đọc sổ rồi nói *"Tôi làm nghề dọn rác, chị Yến ạ. Nhưng không phải để người khác tiện tay ném luôn nhân phẩm của tôi vào đó."*, và kết *"Tôi nhận lời xin lỗi. Nhưng có những thứ nhận rồi cũng không lành lại như cũ."* (cau_tu_dac_trung *người phụ nữ dọn rác*).

### D2. Đòn "vu bắt cóc / cướp công nuôi dưỡng để ép ký giấy từ con"
- **Tình huống:** Gia đình giàu quay lại đòi người (con/cháu) bằng cách bôi nhọ người đã nuôi dưỡng, ép ký giấy từ bỏ.
- **GÀI:** Gài kỷ vật đi cùng đứa trẻ bị bỏ rơi (khăn len vàng có thêu chữ).
- **BÙNG/trả:** Kỷ vật + nhân chứng (hộ sinh/bác sĩ) lật tẩy chính mẹ ruột mới là kẻ bỏ con.
- **Hiệu ứng:** Tức (vu oan người tử tế) → vỡ òa nhân nghĩa.
- **Ví dụ (*người đàn bà bán xôi*):** bà Mộc bị bà Vân vu bắt cóc, ép ký giấy từ con + nhận tiền; bà đưa chiếc khăn len vàng thêu "T.V", mảnh giấy nháp cùng nét chữ, nhân chứng cô Hạnh hộ sinh; chốt *"Bà sinh ra con bé, nhưng bà bỏ nó vì nó là con gái…"* và *"Bà không nhớ cũng được. Nhưng tôi nhớ."* (cau_tu_dac_trung *người đàn bà bán xôi*).

### D3. Đòn "cướp công nuôi dưỡng, viết lại quá khứ"
- **Tình huống:** Nhà giàu (mẹ vợ) toan gán công nuôi con cho mình, ép nạn nhân ký hồ sơ "người đỡ đầu".
- **GÀI:** Gài căn phòng khóa + lời hứa cũ của đứa con.
- **BÙNG/trả:** Mang sổ ghi nợ, biên nhận viện phí, bộ đồ sơ sinh + nhân chứng tới buổi ghi hình, hỏi thẳng "đưa đồng nào".
- **Hiệu ứng:** Tức → hả hê có chừng mực (kết ấm, đắng nhẹ).
- **Ví dụ (*chiếc máy khâu cũ*):** bà Lệ dựng mình là "người đỡ đầu" ép Minh ký hồ sơ; bà Nhung bóc *"Không nhớ cũng phải. Vì cô có đưa đồng nào đâu mà nhớ."* và *"Họ đã viết xong cả câu chuyện rồi. Chỉ còn thiếu sự im lặng của tôi để nó thành sự thật."* (cau_tu_dac_trung *chiếc máy khâu cũ*).

### D4. Đòn "phản đòn bẩn: dùng chính vết thương của nạn nhân để bịt miệng"
- **Tình huống:** Khi bị chất vấn, kẻ ác lật ngược, lấy đúng nỗi đau cũ của nạn nhân ra để dọa/đổ lỗi.
- **GÀI:** Để nạn nhân mang sẵn một "tội oan/yếu điểm" từ trước (mang tiếng bất hiếu, mang tiếng tham).
- **BÙNG/trả:** Tiếng nói đứa trẻ hoặc nhân chứng phá thế; bằng chứng đè bẹp đòn bẩn.
- **Hiệu ứng:** Bức bối → giải tỏa.
- **Ví dụ (*lá thư không người nhận*):** Lộc đổ ngược rằng Thu không về kịp giờ nên muốn đổ lỗi, dùng "vết thương bất hiếu" bịt miệng vợ; con gái Thảo Nhi bước ra bênh mẹ, chốt *"Con không chọn phe. Con chọn sự thật."* (cau_tu_dac_trung *lá thư không người nhận*).

## NHÓM 5 — LẬT MẶT / CAO TRÀO

### E1. Đòn "phiên tòa gia đình" (bữa cơm/họp họ ép ký → tung bằng chứng → xé giấy)
- **Tình huống:** Mẹ chồng/chồng dựng bữa cơm họ hàng làm "tòa án" để ép nữ chính ký giấy từ bỏ; nữ chính lật ngược.
- **GÀI:** Âm thầm gom bằng chứng vào một bìa/hộp, "cẩn thận không bao giờ thừa".
- **BÙNG/trả:** Trình tự chuẩn: đặt bằng chứng giữa bàn → đọc/mở từng thứ → mở ghi âm (nếu có) → **xé tờ giấy ép ký** → tuyên bố ly hôn → dắt con rời đi.
- **Hiệu ứng:** Đỉnh hả hê.
- **Ví dụ (*bữa cơm cuối cùng*):** hồ sơ xanh (giấy chuyển khoản 300 triệu, hóa đơn vàng cưới 82 triệu, sao kê trả góp) → mở ghi âm bà Phượng *"…nó không chịu thì ép nó ký… Nó sĩ diện, không dám cãi đâu"* → xé đôi tờ cam kết → *"Mâm cơm này tôi nấu lần cuối cho nhà này…"* (beats + cau_tu_dac_trung *bữa cơm cuối cùng*). Cùng khuôn: *quyển học bạ*, *tấm ảnh cũ*, *tưởng chồng nghèo*. (Xem Khuôn lặp #11.)

### E2. Đòn "để kẻ ác tự khẳng định bản thật giả trước, rồi tung bản thật"
- **Tình huống:** Kẻ ác cầm một bản giả (di chúc giả) và khăng khăng nó là thật.
- **GÀI:** Im lặng cho đối phương cam kết "đây là thật".
- **BÙNG/trả:** Tung bản công chứng hợp lệ + nhân chứng làm chứng → đối phương cứng họng.
- **Hiệu ứng:** Hả hê kiểu "gậy ông đập lưng ông".
- **Ví dụ (*chiếc tủ gỗ*):** Hạnh để Thủy khẳng định di chúc nguệch ngoạc là thật, rồi tung di chúc công chứng + sổ ghi công + cam kết chữ ký Quang, ông Phúc tổ trưởng làm chứng (beats *chiếc tủ gỗ*).

### E3. Đòn "người tưởng đồng lõa lại là người trả công bằng" (mẹ chồng/mẹ ruột lật vai)
- **Tình huống:** Người tưởng lạnh lùng/khó tính (mẹ chồng) hóa ra là người duy nhất bảo vệ nạn nhân; hoặc mẹ chồng tỉnh ngộ, quay sang xử con ruột.
- **GÀI:** Cho nhân vật này khó nói lời thương, từng làm nạn nhân tủi.
- **BÙNG/trả:** Lá thư/di chúc/cuốn sổ thay họ nói sự thật; hoặc họ tự tay tung bằng chứng.
- **Hiệu ứng:** Nước mắt (thương muộn) + hả hê.
- **Ví dụ:** *chiếc tủ gỗ* — bà Lựu để lại thư *"…mẹ chưa từng coi con là người ngoài"* (cau_tu_dac_trung *chiếc tủ gỗ*); *cuốn sổ xanh* — mẹ chồng Lệ mở cuốn sổ, quát con trai "Ngồi xuống", chốt *"Mẹ tin người đã chăm mẹ từng viên thuốc, hơn người mượn chữ hiếu để che cái sai của mình."* (cau_tu_dac_trung *cuốn sổ xanh*).

### E4. Đòn "tiếng nói đứa trẻ phá băng cao trào"
- **Tình huống:** Giữa thế giằng co của người lớn, một câu của đứa trẻ làm vỡ òa.
- **GÀI:** Cho đứa trẻ quan sát, bị lôi vào hoặc bị dặn giữ bí mật.
- **BÙNG/trả:** Câu hỏi/câu nói ngây thơ đặt đúng lúc; mạnh hơn cả giấy tờ.
- **Hiệu ứng:** Nước mắt + đòn quyết định.
- **Ví dụ (*tưởng chồng nghèo*):** bé Mai *"Con xấu hổ vì bố."* — *"Câu đó mạnh hơn tất cả giấy tờ trên bàn."* (cau_tu_dac_trung *tưởng chồng nghèo*). (Xem Khuôn lặp #14.)

## NHÓM 6 — NHÂN QUẢ / TRẢ GIÁ

### F1. Đòn "người đến vì tiền thì cũng đi vì tiền" (nhân tình tan vỡ khi hết tiền)
- **Tình huống:** Nhân tình bỏ chồng khi anh ta mất tiền/uy tín.
- **GÀI:** Cho nhân tình đòi "một chỗ riêng", giục bán nhà nhanh.
- **BÙNG/trả:** Sau cao trào, nhân tình biến mất/đi theo người giàu hơn.
- **Hiệu ứng:** Hả hê + chiêm nghiệm.
- **Ví dụ:** *chiếc vòng vàng* — "Vy biến mất khi Hưng mất tiền và danh dự"; *nhịn 15 năm* — "Mai bỏ Hùng theo người giàu hơn"; *tưởng chồng nghèo* — "Linh trở mặt với Quân" (beats các truyện tương ứng). (Xem Khuôn lặp #15.)

### F2. Đòn "tha thứ nhưng không tin lại" (nhân quả có kiểm soát, không trả thù cay nghiệt)
- **Tình huống:** Nữ chính/người mẹ không đẩy kẻ sai vào đường cùng nhưng buộc trách nhiệm rõ ràng, giữ lại quyền tự chủ.
- **GÀI:** Cho thấy nạn nhân từng tin tuyệt đối.
- **BÙNG/trả:** Buộc ký giấy nhận nợ/lập biên bản; tự giữ tài sản; dọn ra riêng.
- **Hiệu ứng:** Đắng mà thanh thản.
- **Ví dụ (*mã otp của mẹ*):** bà Lành không kiện con ra tòa, buộc ký giấy nhận nợ trả 8 triệu/tháng, lập biên bản phường, tự giữ điện thoại + OTP; *"Mẹ là mẹ con, nên mẹ không đẩy con vào đường cùng. Nhưng tha thứ không có nghĩa là mẹ giao chìa khóa đời mình cho con lần nữa."* (cau_tu_dac_trung *mã otp của mẹ*). Cùng tinh thần *cuốn sổ xanh*: *"Mẹ có thể cho con ăn bữa cơm, nhưng mẹ không lấy tuổi già của mình để lấp cái hố con tự đào."* (Đây là biểu hiện cụ thể của **Nguyên tắc TONE #18** ở Phần B — kết đắng-ngọt, không trả thù cay nghiệt.)

### F3. Đòn "lời xin lỗi đến quá muộn"
- **Tình huống:** Kẻ sai hối lỗi, nhưng đã hết cơ hội giữ người.
- **GÀI:** Cho nạn nhân từng khao khát đúng câu xin lỗi đó.
- **BÙNG/trả:** Khi lời xin lỗi đến, nạn nhân đã nguội/lạnh; không quay lại.
- **Hiệu ứng:** Nghẹn, thấm.
- **Ví dụ:** *nhịn 15 năm* — *"Có những câu xin lỗi đến muộn quá, không còn mở được cánh cửa nào nữa."*; *quyển học bạ* — bà Lý nói "Mẹ xin lỗi" — *"câu Hạnh chờ 18 năm nhưng đã không còn đủ sức giữ ai"*; *chiếc tủ gỗ* — *"có những giọt nước mắt đến quá muộn. Nó không rửa được những ngày người ta lạnh với mình."* (cau_tu_dac_trung tương ứng).

### F4. Đòn "nhân quả không cần phản diện" (cảnh tỉnh sự vô tâm)
- **Tình huống:** Không có kẻ ác, "đòn" là chính sự vô tâm của con cái với cha mẹ già; cái giá là nỗi cô đơn và một biến cố sức khỏe.
- **GÀI:** Gài vật trục ghi lặng lẽ nỗi chờ đợi (tờ lịch bị gạch, hộp đồ ăn dán tên).
- **BÙNG/trả:** Vật trục được con phát hiện sau biến cố → thức tỉnh.
- **Hiệu ứng:** Nước mắt ân hận + cảnh tỉnh trực tiếp người nghe.
- **Ví dụ (*tờ lịch cũ của bố*):** ông Tịnh gạch chì những ngày con hứa về; câu mở của cháu Sứa *"Mẹ ơi, sao ông ngoại nhớ hết mà mẹ lại không nhớ?"*; chốt *"…đừng để những lần 'hôm khác con về' biến thành vết gạch trên tờ lịch cũ của họ."* (cau_tu_dac_trung *tờ lịch cũ của bố*). Đây là truyện DUY NHẤT trong 16 truyện không có phản diện người.

---

# PHẦN B — KHUÔN LẶP GIỮA NHIỀU TRUYỆN

> Đây là phần lõi để AI tái dùng "công thức quen tai". Mỗi khuôn đã kiểm lại trong `extractions_16truyen.json`. Với khuôn KHÔNG tìm thấy verbatim trong dữ liệu, đánh dấu rõ "chưa thấy verbatim" để không bịa.

### Khuôn #1 — Điện thoại úp màn hình / ra ban công nghe = dấu hiệu phản bội đầu tiên
- **Có trong:** *nhịn 15 năm* ("úp màn hình điện thoại"), *quyển học bạ* ("úp xuống… ra ban công nghe nhỏ"), *tưởng chồng nghèo* ("úp điện thoại, ra ban công nghe máy"), *tấm ảnh cũ* ("Minh úp điện thoại… nghe nhỏ ngoài ban công"), *lá thư không người nhận* ("về muộn, úp điện thoại").
- **Phân tích:** dấu hiệu mở mã hóa "có người thứ ba / có bí mật". Luôn đặt ở đoạn gài (10–20% đầu) và bị nữ chính tự gạt. Đối chiếu: cụm "ban công" xuất hiện trong *bữa cơm cuối cùng, quyển học bạ, tấm ảnh cũ, tưởng chồng nghèo*.

### Khuôn #2 — Truy bằng cách hỏi tên → "Ai nói với em?" = tự thú
- **Có trong:** *nhịn 15 năm* — Lan tung tên "Mai", Hùng phản xạ *"Ai nói với em?"* "tự tố cáo" (beats *nhịn 15 năm*).
- **Phân tích:** câu phản xạ phòng thủ = thừa nhận có chuyện. **Lưu ý:** trong 16 truyện hiện chỉ *nhịn 15 năm* dùng đúng khuôn "hỏi tên → Ai nói với em". Các truyện khác lộ tên nhân tình qua sao kê/tin nhắn (chữ "V"/"Vy" trong *quyển học bạ*, *tưởng chồng nghèo*), không qua câu hỏi này. Dùng được nhưng đừng gán cho truyện không có.

### Khuôn #3 — Máy tính bảng cũ của con/chồng quên đăng xuất = nguồn tin nhắn đồng bộ
- **Có trong:** *chiếc vòng vàng* (máy tính bảng cũ của Hưng còn đồng bộ tin nhắn), *nhịn 15 năm* (máy tính bảng của My còn đăng nhập tài khoản Hùng), *quyển học bạ* (máy tính bảng cũ vẫn đăng nhập tài khoản Quân), *tưởng chồng nghèo* (máy tính bảng cũ của con, "Quân quên đăng xuất").
- **Phân tích:** bằng chứng tin nhắn "trên trời rơi xuống" được hợp thức hóa bằng chi tiết đời thường (thiết bị cũ đồng bộ tài khoản). Đúng quy tắc tác giả mục 14 ("điện thoại từng đồng bộ với máy tính bảng cũ"). Biến thể: *mã otp của mẹ* dùng **điện thoại cũ của chồng quá cố** vẫn nhận email biến động số dư — cùng nguyên lý "thiết bị cũ chưa bị đổi/đăng xuất".

### Khuôn #4 — Bảo vệ chung cư / nhân chứng dân thường vô tình tiết lộ
- **Có trong (xác nhận có vai bảo vệ/nhân chứng dân thường):** *nhịn 15 năm* (bác bảo vệ kể cô váy trắng vào hầm xe + camera hầm xe), *tấm ảnh cũ* (bảo vệ chú Lâm xác nhận người phụ nữ lạ lui tới + camera thang máy), *người phụ nữ dọn rác* (bảo vệ chú Lâm hé lộ camera hành lang dịch vụ), *tưởng chồng nghèo* (bảo vệ chung cư tưởng nhân tình Linh là vợ Quân). Nhân chứng dân thường khác: ông Tư sửa xe (*chiếc máy khâu cũ*), ông Nhuận bưu tá (*lá thư không người nhận*), ông Phúc tổ trưởng (*chiếc tủ gỗ*), bác Dưỡng trưởng thôn (*chuyến xe đêm*), bà Mến hàng xóm (*tờ lịch cũ của bố*).
- **Phân tích:** nhân chứng "thấp" nhưng đáng tin, hợp quy tắc mục 23 (bảo vệ = camera/nhân chứng). **Lưu ý:** cụm "lễ tân" KHÔNG xuất hiện verbatim trong dữ liệu — nếu dùng, đó là biến thể tự thêm, đừng gán cho truyện cụ thể.

### Khuôn #5 — Phản diện nam làm nghề VẬT LIỆU XÂY DỰNG, điềm đạm lúc đầu
- **Có trong:** *tưởng chồng nghèo* (chồng Quân "làm vật liệu xây dựng"), *tờ lịch cũ của bố* (em trai Khải "kinh doanh vật liệu xây dựng" — không phải phản diện ngoại tình mà là nhân vật vô tâm thay sự có mặt bằng tiền).
- **Phân tích:** nghề vật liệu xây dựng = lớp vỏ "đàn ông làm ăn, hay đi sớm về muộn, có khách" → hợp lý hóa việc vắng nhà/giấu tiền. Nhân vật chồng kiểu này thường được mô tả "điềm đạm" lúc đầu (so sánh với *nhịn 15 năm*: "chồng Hùng điềm đạm"). **Lưu ý:** chỉ 2/16 truyện ghi rõ nghề này; đừng khẳng định "tất cả phản diện nam đều vật liệu xây dựng".

### Khuôn #6 — Nữ chính (hoặc người phản đòn) làm KẾ TOÁN
- **Có trong:** *tưởng chồng nghèo* (Hạnh là kế toán, "ghi chép từng khoản"), *tờ lịch cũ của bố* (Viên 46 tuổi, kế toán). *bữa cơm cuối cùng* cũng chứa từ "kế toán" trong dữ liệu (kiểm tra: từ khóa khớp; vai trục là việc Hạnh gom sao kê/giấy chuyển khoản — tư duy "đọc sổ sách").
- **Phân tích:** nghề kế toán hợp lý hóa năng lực "đọc sao kê, lần dòng tiền, lưu chứng từ" — biến nữ chính từ nạn nhân thành người phản đòn có vũ khí giấy tờ. Khớp quy tắc tài chính mục 25 (tiền phải rõ "từ đâu, ai đứng tên, ai được lợi").

### Khuôn #7 — Gaslighting lặp
- **Có trong (xác nhận verbatim):** *nhịn 15 năm* — *"em cứ hay để ý linh tinh"*; *tưởng chồng nghèo* — bị gạt là *"suy diễn"*, *"gặp khách"*.
- **CHƯA thấy verbatim** các biến thể "Em lại bắt đầu rồi đấy" / "Em cứ suy diễn" / "Em cứ hay để ý linh tinh" dưới dạng nguyên văn ngoài hai cụm trên. Khi viết, dùng cụm đã xác nhận (*"để ý linh tinh"*, *"suy diễn"*) làm chuẩn; các biến thể khác là mở rộng hợp lý, không gán cho truyện cụ thể.
- **Phân tích:** câu gaslighting đặt ở đoạn ức chế đầu, kết hợp mẹ chồng chêm "một điều nhịn chín điều lành" (*nhịn 15 năm*) → dồn nữ chính tự nghi ngờ mình.

### Khuôn #8 — Câu tả âm thanh xé giấy
- **Hành động "xé giấy ép ký" CÓ trong:** *bữa cơm cuối cùng* (xé đôi tờ cam kết), *quyển học bạ* (xé tờ giấy bán nhà làm đôi), *tấm ảnh cũ* (xé đôi tập giấy), *tưởng chồng nghèo* (xé đôi tờ giấy ép ký), *bát canh rau ngót* (xé tờ giấy bán nhà), *chuyến xe đêm* (xé tờ cam kết).
- **CHƯA thấy verbatim** câu "Tiếng giấy rách vang lên khô khốc". Trong dữ liệu, cụm "khô khốc" chỉ xuất hiện ở *bát canh rau ngót* (không gắn với câu này). Vậy: **hành động xé giấy là khuôn lặp mạnh (6 truyện)**, nhưng câu tả âm thanh nguyên văn nêu trong brief KHÔNG được xác nhận trong extractions — đừng gán nó cho bất kỳ truyện nào; nếu muốn dùng, coi là câu mẫu tự tạo.

### Khuôn #9 — Mâm cơm / canh nguội = phong vũ biểu hôn nhân
- **Có trong:** *bữa cơm cuối cùng* (mở bằng "bữa cơm nhìn thì đủ người, nhưng lòng ai cũng đã nguội"); *nhịn 15 năm* (*"tình yêu có khi giống bát canh để quên qua đêm. Hâm lại được, nhưng mùi vị không còn như cũ"*; "mâm cơm bắt đầu nguội"; kết *"cơm nóng thì mình ăn"*); *bát canh rau ngót* (canh rau ngót để phần, "Canh còn nóng không? — Nguội rồi"); *quyển học bạ* (*"Bình yên là khi bữa cơm không còn ai phải nuốt nước mắt"*); *tờ lịch cũ của bố* (mâm giỗ nguội lạnh, hộp đồ ăn dán tên).
- **Phân tích:** canh/cơm nguội = lòng người nguội; "hâm lại mất vị" = tình không thể như cũ. Đây là biểu tượng trục mạnh nhất của kênh, hợp quy tắc mục 17–18 (để cảm xúc hiện qua bát canh nguội thay vì kể lể). **Lưu ý:** cụm chính xác "canh nhạt hay lòng người nhạt" / "canh nguội" KHÔNG xuất hiện verbatim; chuẩn xác nhận là hình ảnh "canh hâm lại mất vị" (*nhịn 15 năm*) và "Nguội rồi" (*bát canh rau ngót*).

### Khuôn #10 — Lời dặn của MẸ RUỘT ngày cưới → trả lại ở cao trào
- **Có trong:** *chuyến xe đêm* — *"Đàn bà về nhà người ta, trong túi lúc nào cũng nên có một thứ của mẹ đẻ"* (túi vải hoa); *chiếc vòng vàng* — *"nếu có ngày con khổ quá, thì còn có cái mà tựa vào"* (chiếc vòng); *tưởng chồng nghèo* — *"để lúc nào bí quá, con còn có một thứ của riêng mình"* (đôi bông tai); *bữa cơm cuối cùng* — *"Cái gì nhịn được thì nhịn. Nhưng con đừng để ai coi thường lòng tốt của mình"* (Hạnh chỉ nhớ nửa đầu, cuối truyện nhớ nửa sau); *tấm ảnh cũ* — mẹ ruột dặn làm giấy ghi nhận đóng góp "phòng khi sau này lỡ có chuyện".
- **Phân tích:** lời dặn = "súng Chekhov cảm xúc". Vật của mẹ ruột (vòng/bông tai/túi) là đường lui và biểu tượng lòng tự trọng; câu dặn được "trả" lại đúng cao trào hoặc đoạn lắng. Khớp quy tắc mục 7 (chi tiết nhỏ 3 tầng) + mục 10 (lời dặn cũ phản biện).

### Khuôn #11 — Họp họ ép ký giấy từ bỏ quyền lợi → nạn nhân XÉ giấy
- **Có trong:** *bữa cơm cuối cùng* (giấy "tự nguyện cam kết không khiếu nại, không tranh chấp"), *quyển học bạ* (giấy bán nhà ký sẵn), *tấm ảnh cũ* (giấy "không tranh chấp"), *tưởng chồng nghèo* (giấy xác nhận tiền đưa là "tự nguyện, không được đòi"), *chiếc tủ gỗ* (ép ký không tranh chấp sau khi mẹ chồng mất), *chuyến xe đêm* (ép ký giấy từ bỏ quyền lợi căn nhà), *bát canh rau ngót* (ép ký giấy đồng thuận chuyển nhượng nhà), *người đàn bà bán xôi* (ép ký giấy từ con + nhận tiền), *chiếc máy khâu cũ* (ép ký hồ sơ "người đỡ đầu").
- **Phân tích:** đây là **cao trào điển hình nhất của kênh** (9/16 truyện). Mô-típ "tự nguyện" trên giấy chính là điểm mỉa mai: *"Người ta lấy phần của mình, nhưng vẫn muốn mình ký vào hai chữ tự nguyện"* (*bữa cơm cuối cùng*). Phản đòn chuẩn = trải bằng chứng → xé giấy → tuyên bố không ký. Từ khóa "tự nguyện" xác nhận ở *bữa cơm cuối cùng, người đàn bà bán xôi, tưởng chồng nghèo*.

### Khuôn #12 — Refrain đánh dấu foreshadow ("Câu ấy, tôi nhớ mãi")
- **CHƯA thấy verbatim** câu "Câu ấy, tôi nhớ mãi" trong dữ liệu.
- **Khuôn TƯƠNG ĐƯƠNG có thật:** câu chiêm nghiệm hồi cố mở/đóng đoạn để đánh dấu foreshadow, dạng "Lúc ấy tôi chưa hiểu… / Mãi sau này tôi mới biết…". Xác nhận: *chiếc vòng vàng* — *"Lúc ấy tôi chưa hiểu, có những lời nghe giống lời thương, nhưng thật ra là cái dây buộc"*; *bữa cơm cuối cùng* — *"Mười sáu năm sau, tôi mới biết…"*; *lá thư không người nhận* — *"Nhưng nhiều năm sau, khi một lá thư cũ được tìm thấy… tôi mới biết…"*; *tờ lịch cũ của bố* — câu hỏi của Sứa được lặp lại ở đoạn lật ("Sứa lặp lại câu mở đầu"). Dùng khuôn "tôi mới biết / mãi sau này" làm refrain foreshadow chuẩn của kênh; KHÔNG dùng "Câu ấy, tôi nhớ mãi" như thể nó có trong truyện mẫu.

### Khuôn #13 — Vũ khí hóa quyền sở hữu nhà ("ở nhờ" / "đứng tên" / "nhà của mình")
- **Có trong:** *chiếc tủ gỗ* (Hạnh bị coi "người ở nhờ" dù góp gần 400 triệu; nhà đứng tên mẹ chồng), *chuyến xe đêm* ("ở nhờ", "ăn nhờ", *"Một căn nhà không phải cứ có con ở trong đó thì nó thành nhà của con"*), *cuốn sổ xanh* (Quang: "nhà này là của mẹ tôi, cô ấy không dám đi đâu hết"), *bữa cơm cuối cùng* (để chồng "đứng tên cho thuận tiện"), *nhịn 15 năm* ("nhà của thằng Hùng… là hương hỏa bên này"), *mã otp của mẹ* (ép bán nhà đứng tên mẹ), *quyển học bạ* (sổ đứng tên hai vợ chồng nhưng bị ép bán). Cụm "đứng tên" xác nhận ở *bữa cơm cuối cùng, chiếc tủ gỗ, chuyến xe đêm, mã otp của mẹ, quyển học bạ*.
- **Phân tích:** quyền sở hữu nhà là đòn hạ thấp nhân phẩm phổ biến nhất. Phản đòn = chứng minh phần góp (biên nhận/sao kê) + chốt triết lý "nhà là nơi mình không bị coi rẻ" (*tấm ảnh cũ*).

### Khuôn #14 — Tiếng nói đứa trẻ là điểm vỡ òa (mạnh hơn bằng chứng tiền)
- **Có trong:** *tưởng chồng nghèo* — bé Mai *"Con xấu hổ vì bố"* ("mạnh hơn tất cả giấy tờ"); *tấm ảnh cũ* — My *"Mẹ ơi, mẹ có phải người nhà mình không?"*; *bữa cơm cuối cùng* / *quyển học bạ* — Mai/My *"Bố bán nhà rồi, mẹ con mình ở đâu?"* / "Bố định bán cả chỗ học của con để nuôi ai?"; *bát canh rau ngót* — bé An *"Nếu bán nhà rồi… bà về đâu?"*; *nhịn 15 năm* — My *"Bố làm vậy, mẹ còn buồn hơn"*; *tờ lịch cũ của bố* — Sứa *"sao ông ngoại nhớ hết mà mẹ lại không nhớ?"*; *cuốn sổ xanh* — bé An hé lộ manh mối tiền.
- **Phân tích:** đứa trẻ vừa là manh mối (vô tình kể), vừa là đòn cảm xúc quyết định, vừa là người "chọn phe mẹ" ở kết. Đây là khuôn gần như BẮT BUỘC khi truyện có con. Khớp quy tắc mục 24.

### Khuôn #15 — Nhân tình tan vỡ vì hết tiền
- **Có trong:** *chiếc vòng vàng* (Vy biến mất khi Hưng mất tiền/danh dự), *nhịn 15 năm* (Mai bỏ Hùng theo người giàu hơn), *quyển học bạ* (Vy gắn với việc mua căn A12; khi vỡ thì lộ), *tưởng chồng nghèo* (Linh trở mặt khi tiền không còn chắc).
- **Phân tích:** đóng vòng nhân quả mục 22 — "người đến vì thứ gì thường cũng đi vì thứ đó". Đặt ở đoạn kết để tăng vị "đắng pha bình yên".

### Khuôn #16 — Cao trào (phiên-tòa-gia-đình) đặt RẤT MUỘN (~75–90% độ dài), KHÔNG phải 2/3
- **Kiểm chứng qua vị trí beat trong cấu trúc:** trong các truyện theo khuôn ép-ký, màn lật bài nằm gần cuối chuỗi beats, sau đó mới tới ly hôn + kết. Ví dụ *bữa cơm cuối cùng*: "Hồ sơ xanh & mở ghi âm" và "Xé giấy" là beat 13–14/17. *quyển học bạ*: "Lật bài – phơi bày toàn bộ" + "Mai chất vấn bố" + "Hạnh xé giấy" là beat 15–17/20. *tưởng chồng nghèo*: "Lật bài", "Con xấu hổ vì bố", "Xé giấy" là beat 9–11/14. *tấm ảnh cũ*: "Vạch mặt ngày giỗ" là beat 9/11.
- **Phân tích:** cao trào dồn về cuối để đoạn ức chế giữa kéo dài đủ "tức", đúng tinh thần mục 12 (cú đẩy mỗi 2.000–3.000 ký tự) và mục 15 (cao trào là đoạn chờ nhất). Sau cao trào vẫn còn 1–2 beat lắng/nhân quả (về nhà mẹ ruột, một năm sau) — KHÔNG kết ngay sau khi xé giấy.
- **Khác biệt cần nhớ:** tỷ lệ gợi ý trong `Kể-Chuyện.txt` mục 2 ghi cao trào ở ~20–25% cuối; dữ liệu thực cho thấy điểm NỔ thường rơi vào ~75–90% chiều dài, phần còn lại dành cho hậu quả/dư âm.

### Khuôn #17 — Khung dẫn chuyện của HOST kênh "Sau Cơn Mưa" (mở & đóng truyện)
- **Có trong (xác nhận verbatim trong `ngoi_ke`, 10/16 truyện):** *bữa cơm cuối cùng, chiếc máy khâu cũ, chiếc vòng vàng, mã otp của mẹ, người phụ nữ dọn rác, người đàn bà bán xôi, nhịn 15 năm, quyển học bạ, tờ lịch cũ của bố, tưởng chồng nghèo*. Mẫu xác nhận: *chiếc vòng vàng* — "xen lời dẫn của host kênh 'Sau Cơn Mưa' ở đầu và cuối"; *tưởng chồng nghèo* — "mở và đóng truyện bằng lời dẫn của host kênh 'Sau Cơn Mưa'"; *chiếc máy khâu cũ* — "xen lời dẫn của host… ở mở đầu và kết"; *bữa cơm cuối cùng* — "lồng trong khung dẫn chuyện của host kênh 'Sau Cơn Mưa' mở và đóng".
- **Phân tích:** đây là khuôn KHUNG (frame narrative) cố định: host mở bằng một câu hook/đặt vấn đề phổ quát ("nếu một ngày…", "bạn đã bao giờ…"), trao mic cho ngôi thứ nhất ("tôi") kể lại theo lối hồi tưởng, rồi host đóng bằng câu chiêm nghiệm + lời mời tương tác (đăng ký kênh / để lại bình luận). Truyện ngôi thứ nhất luôn nằm BÊN TRONG khung host. **Lưu ý:** 6/16 truyện còn lại trong dữ liệu không ghi rõ vai host trong `ngoi_ke`, nhưng vẫn là ngôi thứ nhất hồi tưởng — khi viết mới, mặc định bọc khung host trừ khi có lý do bỏ.

### Khuôn #18 (Nguyên tắc TONE — gần như BẮT BUỘC) — Kết "đắng-ngọt": thắng bằng sự thật & lòng tự trọng, KHÔNG trả thù cay nghiệt
- **Có trong (xác nhận lặp xuyên suốt `diem_dat_gia`):** *bữa cơm cuối cùng* ("nhân vật không hả hê mà chọn lòng tự trọng… vừa giải tỏa vừa lay nước mắt"); *người phụ nữ dọn rác* ("trả đũa không bạo lực, không hả hê rẻ tiền mà bằng nhân phẩm… kết đắng-ngọt 'có những thứ nhận rồi cũng không lành lại như cũ'"); *chiếc máy khâu cũ* ("kết bằng hòa giải ấm áp thay vì trả đũa cay nghiệt"); *mã otp của mẹ* ("kết tự trọng, không bi lụy nhưng đắng"); *nhịn 15 năm* ("hả hê có lý có tình thay vì đánh ghen ầm ĩ"); *tấm ảnh cũ* ("nữ chính không khóc lóc đánh ghen mà thắng bằng sự thật, lý trí và lòng tự trọng").
- **Phân tích:** đây là DNA tone của kênh, không chỉ là một "đòn" lẻ. Công thức "ăn khách": ức chế dồn nén tối đa → lật mặt bằng **bằng chứng/sự thật** (không bằng bạo lực, không chửi bới) → kết **đắng-ngọt có kiểm soát** (giữ lòng tự trọng, buộc trách nhiệm rõ nhưng không đẩy kẻ sai vào đường cùng). Khoái cảm trả đũa đến từ "gậy ông đập lưng ông" + chính nghĩa, KHÔNG từ sự cay nghiệt. F2 (Phần A) là biểu hiện cụ thể của nguyên tắc này. Vi phạm tone (cho nữ chính chửi rủa, đánh ghen, hả hê độc ác) = lệch chất kênh.

### Khuôn #19 (Insight chọn motif — vì sao motif "ăn") — Bám NỖI ĐAU PHỔ QUÁT để chọn đòn
- **Có trong (rút từ `diem_dat_gia` toàn bộ 16 truyện):** mỗi truyện được chính dữ liệu chỉ ra nó "ăn" vì chạm đúng một nỗi đau/nỗi sợ phổ quát của khán giả mục tiêu. Bản đồ insight:
  - **Phụ nữ làm dâu bị xóa công** (góp tiền/công/tuổi trẻ nhưng "giấy tờ không đứng tên mình") → *bữa cơm cuối cùng, chiếc tủ gỗ, tấm ảnh cũ, quyển học bạ*.
  - **Vợ bị ngoại tình + mẹ chồng đồng lõa, bị đạo lý "nhịn" bịt miệng** → *nhịn 15 năm, chiếc vòng vàng, tưởng chồng nghèo*.
  - **Cha mẹ già bị con cái vô tâm / chiếm đoạt** ("tưởng gửi tiền đều là trọn hiếu", "có những thứ không thể chuyển khoản") → *tờ lịch cũ của bố, mã otp của mẹ, bát canh rau ngót, cuốn sổ xanh*.
  - **Người lao động thấp cổ bé họng khao khát được tôn trọng & gọi đúng tên** → *người phụ nữ dọn rác*.
  - **Cha mẹ sợ con thành đạt rồi xấu hổ vì gốc nghèo / công nuôi bị cướp** → *chiếc máy khâu cũ, người đàn bà bán xôi*.
  - **Người bị oan vì người thân giấu sự thật** → *lá thư không người nhận, chuyến xe đêm*.
- **Phân tích:** trước khi lắp đòn, AI nên CHỌN một nỗi đau phổ quát ở trên làm "lõi đồng cảm", rồi mới chọn vật trục + chuỗi đòn quanh nó. Hai cảm xúc cốt phải song hành: **gây tức** (bất công, liên minh phản bội, bị coi rẻ) + **lay nước mắt** (tình mẫu tử/phụ tử, lòng tự trọng, sự chờ đợi). Motif "ăn" nhất là khi nỗi đau càng phổ quát và càng "đời thường có thể xảy ra với chính người nghe".

---

# PHẦN C — GHI CHÚ CHỐNG LẪN (đọc trước khi gán ví dụ)

- **Vàng cưới vs vòng vàng vs bông tai — KHÁC NHAU:**
  - *chiếc vòng vàng* = **chiếc vòng** khắc "Mẹ - Mai, 2008", chồng nói bán nhưng tặng nhân tình Vy.
  - *tưởng chồng nghèo* = **đôi bông tai** mẹ tặng, Hạnh tự bán để đưa chồng 100 triệu.
  - *người đàn bà bán xôi* = bà Mộc **bán đôi bông tai cưới** để nuôi An đi học (không liên quan ngoại tình).
  - *bữa cơm cuối cùng* / *chiếc tủ gỗ* = **bán vàng cưới** lấy tiền góp mua/sửa nhà.
  Đừng gọi nhầm "vòng" thành "bông tai" hay ngược lại.
- **"người đàn bà bán xôi" vs "tưởng chồng nghèo" — KHÁC NHAU:**
  - *người đàn bà bán xôi* = mẹ nuôi bán xôi, drama nhận con/vu bắt cóc, mẹ ruột bỏ con vì trọng nam.
  - *tưởng chồng nghèo* = vợ kế toán, chồng giả nghèo để moi tiền vợ nuôi nhân tình.
  Hai truyện này KHÔNG liên quan; đừng trộn "bán xôi" với "tưởng chồng nghèo".
- **Vật/màu đỏ trong *người phụ nữ dọn rác*:** dữ liệu verbatim là **"phong bì đỏ"** (đựng hơn 40 triệu viện phí, thứ bị mất) và **"vật màu đỏ"** (camera quay Nam nhét vào áo khoác). Đừng rút gọn thành "vật đỏ" mơ hồ; giữ đúng "phong bì đỏ" / "vật màu đỏ".
- **Cuốn sổ bìa xanh xuất hiện ở NHIỀU truyện nhưng vai khác nhau:** *bát canh rau ngót* (mẹ ghi tiền cho con + bát canh), *cuốn sổ xanh* (mẹ chồng ghi việc con trai lấy tiền), *người phụ nữ dọn rác* (lao công ghi đồ nhặt-trả), *tờ lịch cũ của bố* (sổ ghi lần con hứa). Phải nói rõ sổ của ai, ghi gì.
- **Con số tiền chỉ gán khi có verbatim:** ví dụ trong *bát canh rau ngót*, chỉ có "80 triệu đưa anh Thành mua chung cư" là verbatim; anh Quý chỉ "hay về mượn tiền mẹ" (KHÔNG có con số). Tránh khái quát kiểu "dồn tiền cho hai anh" làm mờ con số thực; nếu khái quát, phải nói rõ con số chỉ đúng cho Thành.
- **Mẹ chồng có thể là PHẢN DIỆN hoặc ÂN NHÂN:** phản diện (*bữa cơm cuối cùng, chiếc vòng vàng, chuyến xe đêm, nhịn 15 năm, quyển học bạ, tấm ảnh cũ, tưởng chồng nghèo*); ân nhân/lật vai tích cực (*chiếc tủ gỗ* — bà Lựu; *cuốn sổ xanh* — bà Lệ tỉnh ngộ). Đừng mặc định mẹ chồng luôn ác.
- **Người kể có thể KHÔNG phải nữ chính trẻ:** người kể là **mẹ chồng** (*cuốn sổ xanh*), **mẹ già** (*mã otp của mẹ*), **mẹ nuôi** (*người đàn bà bán xôi*), **con gái trưởng thành** (*tờ lịch cũ của bố, lá thư không người nhận, bát canh rau ngót*), **lao công** (*người phụ nữ dọn rác*), **mẹ thợ may** (*chiếc máy khâu cũ*). Dù người kể là ai, vẫn nằm trong khung host "Sau Cơn Mưa" (Khuôn #17).
- **Không bịa tên nhân vật.** Dùng đúng tên trong bảng ở đầu tài liệu / trong `nhan_vat` của từng object.

---

# PHẦN D — CHECKLIST KHI LẮP MỘT TRUYỆN MỚI TỪ THƯ VIỆN

0. **Chọn nỗi đau phổ quát làm lõi đồng cảm trước tiên** (Khuôn #19) — làm dâu bị xóa công / ngoại tình + mẹ chồng đồng lõa / cha mẹ già bị vô tâm / người lao động khao khát được tôn trọng… Mọi đòn sau xoay quanh lõi này.
1. Bọc toàn truyện trong **khung dẫn của host "Sau Cơn Mưa"** (Khuôn #17): host mở bằng hook phổ quát → ngôi thứ nhất hồi tưởng → host đóng + mời tương tác.
2. Chọn 1 vật trục (canh/sổ/vòng/bông tai/tủ/khăn/tờ lịch/điện thoại cũ) — gài 3 tầng (mục 7 quy tắc).
3. Chọn lời dặn của mẹ ruột (Khuôn #10) — chỉ cho nữ chính nhớ nửa đầu, trả nửa sau ở cao trào.
4. Gài 2–3 dấu hiệu phản bội đầu (Khuôn #1) + 1 câu gaslighting (Khuôn #7).
5. Cho nữ chính nghề kế toán hoặc lý do chính đáng để đọc sao kê (Khuôn #6); tiền phải CÓ THẬT bị dùng sai (Nhóm C1), không bịa nợ.
6. Bằng chứng tin nhắn = máy tính bảng/điện thoại cũ chưa đăng xuất (Khuôn #3); nhân chứng = bảo vệ/tổ trưởng/hàng xóm (Khuôn #4).
7. Cao trào = phiên tòa gia đình ép ký giấy "tự nguyện" → trải bằng chứng → (mở ghi âm) → tiếng nói đứa trẻ phá băng (Khuôn #14) → XÉ giấy (Khuôn #11) → tuyên bố ly hôn/không ký.
8. Đặt cao trào ở ~75–90% (Khuôn #16); chừa 1–2 beat lắng (về nhà mẹ ruột, một năm sau).
9. Nhân quả: nhân tình bỏ đi khi hết tiền (Khuôn #15); lời xin lỗi đến muộn (F3); tha thứ nhưng không tin lại (F2).
10. Vũ khí hóa quyền sở hữu nhà phải bị bẻ lại bằng chứng từ góp tiền (Khuôn #13).
11. **Giữ đúng TONE đắng-ngọt (Khuôn #18 — BẮT BUỘC):** nữ chính thắng bằng sự thật + lòng tự trọng, KHÔNG đánh ghen/chửi rủa/trả thù cay nghiệt. Kết bằng vật trục quay lại + câu chiêm nghiệm về lòng tự trọng/"nhà là nơi không bị coi rẻ".
