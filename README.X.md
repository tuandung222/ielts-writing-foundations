# IELTS Writing trong 7 ngày

Lộ trình bằng tiếng Việt cho người thi IELTS Academic, mục tiêu Writing 6.5, và đã lâu không viết gì dài, kể cả bằng tiếng Việt. Tuần học đi từ việc nghĩ ý và lập dàn ý bằng tiếng Việt, sang viết câu tiếng Anh, rồi mới tới bấm giờ.

## Nội dung

- **Bảy bài học**, mỗi ngày có lịch đủ và lịch rút gọn, bài khởi động tiếng Việt, bài giảng, bài tập và phần tự kiểm tra.
- **Bộ từ vựng 318 cụm**, có câu ví dụ và phần luyện nhớ ngay trên trang. Bản tải về dùng được cho Anki.
- **25 mẫu ngữ pháp**, mỗi mẫu có khung, ví dụ, lỗi người Việt hay mắc và bài tập kèm đáp án. Thêm phần sửa lỗi 85 câu làm ngay trên trang.
- **Bảy trang kỹ năng Task 2**: đọc đề, tìm ý, viết đoạn, mở bài và kết bài, diễn đạt lại, mạch văn, hai mươi lỗi hay gặp.
- **Năm dạng đề Task 2**, mỗi dạng có ba khung dàn ý, một đề làm trọn từ đầu tới cuối và ba đề luyện.
- **Task 1 theo bảy loại hình**: đường, cột, tròn, bảng, hai hình, quy trình, bản đồ. Mỗi loại có một ví dụ làm từng bước và một đề luyện kèm bài mẫu.
- **Sáu bài viết tiếng Việt**: câu, đoạn, lập luận, dẫn chứng, liên kết, phản bác.
- **Ba bài viết có hướng dẫn từng bước**, cho lúc đọc đề xong mà chưa biết viết gì.
- **Mười hai chủ đề**, mỗi chủ đề có bảng ý tưởng, từ vựng, đoạn mẫu, tám câu dịch và một đoạn văn tự viết.
- **24 đề Task 2**, mỗi đề có dàn ý và một bài viết trọn. Thêm 6 đề Task 1 và một bài mức 6 được phân tích rồi viết lại.
- **Trang tập chấm** dựa trên bốn bài của thí sinh mà IELTS công bố kèm band.
- **Kế hoạch bốn tuần sau đó**, 15 phút mỗi ngày, để giữ việc viết ở cả hai thứ tiếng.

Đọc trên web: <https://tuandung222.github.io/ielts-writing-foundations/>

## Chạy trên máy

```bash
uv sync
```

```bash
uv run mkdocs serve
```

## Sửa bộ từ và bộ câu

Từ vựng nằm ở `du-lieu/tu-vung/*.txt`, mỗi dòng: `cụm | nghĩa | câu ví dụ có [phần cần nhớ] | cách nói tương đương; ...`, trường cuối không bắt buộc, dấu `*` đầu dòng là cụm cốt lõi. Câu sửa lỗi ngữ pháp nằm ở `du-lieu/sua-loi.txt`. Bảng và phần luyện trên trang được dựng từ các file này. Biểu đồ Task 1 vẽ bằng `scripts/ve_bieu_do.py`.

## Kiểm tra

```bash
uv run pytest
```

```bash
uv run mkdocs build --strict
```

## Nguồn và giới hạn

Cấu trúc bài thi và thang chấm lấy từ tài liệu trên ielts.org, xem [docs/kho/nguon.md](docs/kho/nguon.md). Đề, bài mẫu và số liệu là tự soạn, chưa được giám khảo IELTS xem qua. Bài viết của người học chỉ lưu trong trình duyệt của họ. Repo độc lập với các đơn vị tổ chức thi.
